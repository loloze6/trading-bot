"""Verification helper, step 5. One closed-book model call reads a test plan and a description of its backtest record,
and writes a Python function, measure(bars), that applies the plan's criterion to the record. A small runner executes it
on the record and saves the verdict.

  python make_verdict.py path/to/PLAN.md --python path/to/venv/bin/python
Options: --records-root (default: ../../04_backtest/backtests), --verdicts-dir (default: ../verdicts next to this folder),
--model (default: the strongest), --measure (an earlier verdict's measure.py applied as it is: no model call).

The model sees only the system prompt and the request (the plan, the config, the record description, and the coins,
windows and columns of this record): no data, no tools, no files, an empty working folder. The runner executes the
model's function on the record, in a separate process, with the venv's Python. Saved per plan, in verdicts/<plan id>/:
verdict.md (status and evidence), measure.py (the function), result.json (what it returned), size.json (the idea's size,
computed by code from the record's prices and forecast: common/measures.md, "The size of an idea"; not for a mismatch).
One line in INDEX.md.

The regime (common/regime.md, the regime's contract): each bar's regime is in the record (its regime_trend and
regime_agitation columns, written by step 4); the model's program reads them and never computes a regime. The part of
the situation check "the strategy acts in its regime" is done here, by code, from those columns (regime_check).
"""
import argparse, gzip, json, os, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMON = HERE.parents[1] / "common"
sys.path.insert(0, str(COMMON))
import regime as R  # noqa: E402  (the regime's names and the record's columns, common/regime.py)
import completeness  # noqa: E402  (is the record complete and up to date, common/completeness.py)
from lib import common_text, call, write_atomic, check_windows, record_data_use  # noqa: E402  (shared helpers, common/lib.py)
from idea_size import size as idea_size  # noqa: E402  (the size of an idea, common/measures.md)

ATTEMPTS = 3
STATUSES = ("confirmed", "rejected", "inconclusive", "not observable", "mismatch")   # what measure(bars) may return: the plan's rules
NO_EFFECT_CASES, NO_EFFECT_T = 30, 1.0   # common/verdicts.md: "no effect" needs 30 cases and a t below 1 in the idea's direction
CONFIRM_T = re.compile(r"\bt\b[^0-9.;]{0,40}?([+\-−]?)\s*\d+(?:\.\d+)?")   # the first t threshold of a Confirm rule

RUNNER = r'''
import glob, json, os, sys
import pandas as pd
record, script, common = sys.argv[1], sys.argv[2], sys.argv[3]
only = set(sys.argv[4].split(",")) if len(sys.argv) > 4 and sys.argv[4] else None   # these windows only (the check folds)
sys.path.insert(0, common)
import regime   # the record's regime columns (common/regime.py, with_columns: an older record gets them in memory)
bars = {}
for coin in sorted(d for d in os.listdir(record) if os.path.isdir(os.path.join(record, d))):
    for w in sorted(glob.glob(os.path.join(record, coin, "w*", "bars.csv.gz")), key=lambda p: int(p.split(os.sep)[-2][1:])):
        if only is not None and w.split(os.sep)[-2] not in only:
            continue
        df = regime.with_columns(pd.read_csv(w, low_memory=False), coin, record)
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        bars.setdefault(coin, {})[w.split(os.sep)[-2]] = df
ns = {}
exec(compile(open(script).read(), script, "exec"), ns)
out = ns["measure"](bars)
print("RESULT_JSON=" + json.dumps(out, default=float))
'''


def plan_header(text):
    m = re.match(r"\s*---\n(.*?)---\n", text, re.S)
    return {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)} if m else {}


def record_summary(record):
    """Coins, windows, rows per window and the columns of this record, for the request (no values)."""
    lines, columns = [], None
    for coin in sorted(p for p in record.iterdir() if p.is_dir()):
        ws = sorted(coin.glob("w*/bars.csv.gz"), key=lambda p: int(p.parent.name[1:]))
        rows = []
        for w in ws:
            with gzip.open(w, "rt") as f:
                header = f.readline().strip().split(",")
                rows.append(f"{w.parent.name}: {sum(1 for _ in f)} bars")
            columns = columns or header
        lines.append(f"{coin}: " + ", ".join(rows))
    usable = [c for c in (columns or []) if not re.match(r"(confidence|strategy|balances\.|postRebalance_balances\.|debug_approve|debug_execute|debug_info\.(regime_|forecast_delta|bars_in))", c)]
    return "\n".join(lines), usable


def extract_code(text):
    m = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    code = m.group(1) if m else text
    if "def measure(" not in code:
        raise ValueError("the answer has no function measure(bars)")
    return code


def check_result(out):
    """Refuse only a major deviation: not a dict, no valid status, no main measure, no case count."""
    if not isinstance(out, dict):
        raise ValueError("measure(bars) did not return a dict")
    if out.get("status") not in STATUSES:
        raise ValueError(f"status must be one of {STATUSES}, got {out.get('status')!r}")
    sc = out.get("situation_check")
    if not isinstance(sc, dict) or not isinstance(sc.get("agreement"), (int, float)) or not isinstance(sc.get("passed"), bool):
        raise ValueError("situation_check must be a dict with a numeric agreement and a true/false passed")
    if (out["status"] == "mismatch") == sc["passed"]:
        raise ValueError("the status must be mismatch exactly when the situation check has not passed")
    if out["status"] == "mismatch":
        for k in ("decided_by", "reading"):
            if not isinstance(out.get(k), str) or not out[k].strip():
                raise ValueError(f"{k} must be a sentence")
        return
    sup = out.get("supporting_check")
    if out["status"] == "confirmed" and isinstance(sup, dict) and sup.get("passed") is False:
        raise ValueError("the status is confirmed but the supporting check failed: a confirm needs the check to pass (inconclusive)")
    mm = out.get("main_measure")
    if not isinstance(mm, dict) or "value" not in mm:
        raise ValueError("main_measure must be a dict with a value")
    st = mm.get("statistic")
    if st is not None and not (isinstance(st, dict) and "value" in st):
        raise ValueError("main_measure.statistic must be null or a dict with a value")
    if not isinstance(out.get("counts"), dict) or not out["counts"] or not all(isinstance(v, (int, float)) for v in out["counts"].values()):
        raise ValueError("counts must be a non-empty dict of numbers, one per count the plan's minimums refer to")
    for k in ("decided_by", "reading"):
        if not isinstance(out.get(k), str) or not out[k].strip():
            raise ValueError(f"{k} must be a sentence")


REGIME_SHARE = 0.9                  # the situation check's 90 %, for its regime part (system_prompt.md)


def plan_regime(plan_text):
    """The regime the plan names (its `Regime:` line, written by step 3's code), or None."""
    m = re.search(r"^Regime:\s*(.+)$", plan_text, re.M)
    return R.regime_name(m.group(1).split("(")[0]) if m else None


def regime_check(record, plan_text):
    """The part "the strategy acts in its regime" of the situation check, done by code from the record's regime
    columns (common/regime.md, the regime's contract), never by the model's program: the share of the active bars
    (forecast not 0) that are in the regime the plan names. None when the plan names none."""
    import pandas as pd
    name = plan_regime(plan_text)
    if not name:
        return None
    active = inside = 0
    for coin in sorted(p for p in record.iterdir() if p.is_dir()):
        for f in coin.glob("w*/bars.csv.gz"):
            d = pd.read_csv(f, usecols=lambda c: c in ("timestamp", "forecast") + tuple(R.COLUMNS.values()))
            d = R.with_columns(d, coin.name, record)
            on = d["forecast"].fillna(0) != 0
            active += int(on.sum())
            inside += int((on & R.in_regime(d, name)).sum())
    share = inside / active if active else None
    return {"regime": name, "active_bars": active, "in_regime": inside, "share": share,
            "passed": share is None or share >= REGIME_SHARE}


def regime_line(rc):
    """The regime part of the situation check, in one line."""
    if rc["share"] is None:
        return f"Regime check (code, the record's columns): no active bar; the plan's regime is {rc['regime']}."
    return (f"Regime check (code, the record's columns): {pct(rc['share'])} of the active bars are in {rc['regime']} "
            f"({rc['in_regime']} of {rc['active_bars']}; 90 % needed).")


MIN_CASES, MIN_DAYS = 100, 30       # the verdict's own minimum (system_prompt.md), for the direction check too


def run_measure(python, record, code, only=None):
    """The measure's result on the record (only these windows when given), or raises ValueError."""
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "measure.py"
        script.write_text(code)
        runner = Path(tmp) / "runner.py"
        runner.write_text(RUNNER)
        r = subprocess.run([python, "-I", str(runner), str(record), str(script), str(COMMON)] + ([",".join(only)] if only else []),
                           cwd=tmp, capture_output=True, text=True, timeout=1800)
    m = re.search(r"^RESULT_JSON=(.*)$", r.stdout, re.M)
    if r.returncode or not m:
        raise ValueError("the function failed when run on the record: " + (r.stderr.strip().splitlines() or ["no output"])[-1][:400])
    return json.loads(m.group(1))


def count_of(counts, word):
    """The measure's own count of `word` (cases, days): the smallest count whose name holds the word; for cases, the
    smallest count when no name holds it (measures name their counts freely: "grid cases", "independent cases")."""
    nums = {k: v for k, v in counts.items() if isinstance(v, (int, float))}
    named = [v for k, v in nums.items() if word in k.lower()]
    if named:
        return min(named)
    return min(nums.values()) if word == "case" and nums else None


def direction_check(out, sub):
    """common/explore_and_check.md: the check folds' result `sub` (None: could not run) against the verdict `out`.
    Returns (agrees: True, False or None for not judged, why)."""
    if sub is None:
        return None, "the measure could not run on the check folds alone"
    mm, sm = out.get("main_measure") or {}, (sub.get("main_measure") or {})
    cases, days = count_of(sub.get("counts") or {}, "case"), count_of(sub.get("counts") or {}, "day")
    if cases is None or cases < MIN_CASES or (days is not None and days < MIN_DAYS):
        return None, f"too few cases on the check folds ({cases} cases, {days} days)"
    v, w = mm.get("value"), sm.get("value")
    if v is None or w is None or v == 0:
        return None, "no main measure to compare"
    return (w > 0) == (v > 0), f"main measure {w:+.4g} on the check folds against {v:+.4g} on every fold"


def idea_direction(plan_text):
    """common/verdicts.md: the side of the plan's confirm rule, from the sign of the first t threshold in its "Confirm:"
    line: +1 (t ≥ 2), -1 (t ≤ -2), None when the line or its t threshold is not found."""
    m = re.search(r"^- Confirm:(.*?)(?=^- Reject:|\Z)", plan_text, re.M | re.S)
    k = CONFIRM_T.search(m.group(1)) if m else None
    return None if not k else (-1 if k.group(1) in ("-", "−") else 1)


def effect_check(out, plan_text):
    """common/verdicts.md, the rule of "no effect", on an inconclusive or rejected result `out` of the plan's criterion.
    Returns the check's record (None for any other status): no_effect True or False, and why."""
    if out["status"] == "rejected":
        return {"no_effect": True, "why": "the plan's reject rule is met"}
    if out["status"] != "inconclusive":
        return None
    st = (out.get("main_measure") or {}).get("statistic")
    t, side = (st.get("value") if isinstance(st, dict) else None), idea_direction(plan_text)
    cases = count_of(out.get("counts") or {}, "case")
    if not isinstance(t, (int, float)) or side is None or cases is None:
        return {"no_effect": False, "why": "no t, no t threshold in the plan's confirm rule, or no count: absence is not shown",
                "t_in_idea_direction": None, "cases": cases}
    tt = side * t
    ok = cases >= NO_EFFECT_CASES and tt < NO_EFFECT_T
    why = (f"t in the idea's direction {tt:+.3f} ({'below' if tt < NO_EFFECT_T else 'not below'} {NO_EFFECT_T:g}), "
           f"{fmt(cases)} cases ({NO_EFFECT_CASES} needed)")
    return {"no_effect": ok, "why": why, "t_in_idea_direction": tt, "cases": cases}


def pct(v):
    return f"{100 * v:.0f} %" if isinstance(v, (int, float)) else str(v)


def fmt(v):
    return f"{v:.6g}" if isinstance(v, float) else str(v)


def size_line(s):
    """The idea's size, in words, for verdict.md."""
    if not s or not s.get("cases"):
        return "- Size: no case to measure"
    p = lambda v: f"{100 * v:+.2f} %"
    sure = (f" (t {s['unusual_move_t']:.2f}, the cases of one day together: {s['case_days']} days)"
            if s.get("unusual_move_t") is not None else "")
    return (f"- Size: unusual move {p(s['unusual_move'])}{sure} per case over {s['horizon_bars']} bars, "
            f"{s['strength']:.3f} of the coin's usual move ({100 * s['usual_move']:.2f} %); normal drift in its direction "
            f"{p(s['normal_drift'])}, total {p(s['total_move'])}; {s['cases']} cases")


def render(d, plan_id, h, out, plan_path, record, size=None):
    """verdict.md, from what the function returned, and the idea's size."""
    chk = out.get("situation_check") or {}
    if out["status"] == "mismatch":
        lines = ["---", f"plan: {plan_id}", f"idea: {h.get('idea', '')}", f"fit: {h.get('fit', 'not given')}", "status: mismatch", "---",
                 f"Situation check: {pct(chk.get('agreement'))} of the active bars are bars of the plan's situation on its side (90 % needed).",
                 ] + ([regime_line(out["regime_check"])] if out.get("regime_check") else []) + [
                 f"- Decided by: {out['decided_by']}", f"- Reading: {out['reading']}",
                 f"Plan: `steps_cards/{os.path.relpath(plan_path, HERE.parents[1])}`",
                 f"Record: `steps_cards/{os.path.relpath(record, HERE.parents[1])}`", "Measure: `measure.py`"]
        write_atomic(d / "verdict.md", "\n".join(lines) + "\n")
        return
    mm, sc = out["main_measure"], out.get("supporting_check")
    stat = f"; {mm['statistic'].get('name', 'statistic')}: {fmt(mm['statistic'].get('value'))}" if isinstance(mm.get("statistic"), dict) else ""
    lines = ["---", f"plan: {plan_id}", f"idea: {h.get('idea', '')}", f"fit: {h.get('fit', 'not given')}", f"status: {out['status']}", "---",
             f"Situation check: {pct(chk.get('agreement'))} of the active bars match the plan's situation and side",
             ] + ([regime_line(out["regime_check"])] if out.get("regime_check") else []) + [
             "Evidence:",
             f"- Main measure: {mm.get('name', '')}: {fmt(mm.get('value'))}{stat} (threshold: {mm.get('threshold', '')})",
             (f"- Supporting check: {sc.get('name', '')}: {fmt(sc.get('value'))}, passed: {sc.get('passed')}" if isinstance(sc, dict) else "- Supporting check: none"),
             "- Counts: " + ", ".join(f"{k}: {fmt(v)}" for k, v in out["counts"].items()),
             f"- Decided by: {out['decided_by']}",
             f"- Reading: {out['reading']}",
             size_line(size)] + ([check_line(out["direction_check"])] if out.get("direction_check") else []) + (
             [f"- Effect check (common/verdicts.md): {'no effect' if out['effect_check']['no_effect'] else 'unclear'}: "
              f"{out['effect_check']['why']}"] if out.get("effect_check") else []) + [

             f"Plan: `steps_cards/{os.path.relpath(plan_path, HERE.parents[1])}`",
             f"Record: `steps_cards/{os.path.relpath(record, HERE.parents[1])}`",
             "Measure: `measure.py`"]
    write_atomic(d / "verdict.md", "\n".join(lines) + "\n")


def check_line(c):
    """The direction check in one line (common/explore_and_check.md)."""
    said = {True: "agrees", False: "disagrees", None: "not judged"}[c.get("agrees")]
    on = c["half"] if c.get("half") else f"folds {c.get('folds')}"
    return f"- Direction check on {on} (the years step 7 does not explore): {said}: {c.get('why')}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("plan", type=Path)
    a.add_argument("--python", required=True, help="the interpreter of a venv with trading-bot/requirements.txt")
    a.add_argument("--records-root", type=Path, default=HERE.parents[1] / "04_backtest" / "backtests")
    a.add_argument("--verdicts-dir", type=Path, default=HERE.parent / "verdicts")
    a.add_argument("--model", default="claude-opus-5-5")
    a.add_argument("--measure", type=Path, help="an earlier verdict's measure.py, applied as it is to this record (the "
                   "same criterion on other dates or coins): no model call")
    args = a.parse_args()

    plan_path = args.plan.resolve()
    plan_id, plan_text = plan_path.stem, plan_path.read_text()
    h = plan_header(plan_text)
    record = args.records_root.resolve() / plan_id
    index_path = args.verdicts_dir / "INDEX.md"
    args.verdicts_dir.mkdir(parents=True, exist_ok=True)

    def index_line(line):
        lines = [l for l in (index_path.read_text().splitlines() if index_path.exists() else []) if not l.startswith(plan_id + ":")]
        write_atomic(index_path, "".join(l + "\n" for l in sorted(lines + [line])))

    if h.get("outcome", "plan") != "plan" or not list(record.glob("*/w*/bars.csv.gz")):
        why = f"the plan is {h['outcome']}" if h.get("outcome", "plan") != "plan" else "no backtest record"
        index_line(f"{plan_id}: no verdict: {why}")
        print(f"no verdict ({why}): {plan_id}")
        return

    if why := completeness.why_not(record, completeness.local(record)):        # no answer on a record with a hole (common/completeness.py)
        index_line(f"{plan_id}: no verdict: the backtest is {why}")
        print(f"no verdict (the backtest is {why}): {plan_id}")
        return

    config = (plan_path.with_name(plan_id + "_config.json")).read_text()
    windows, columns = record_summary(record)
    system = (HERE / "system_prompt.md").read_text()
    request = (f"[TEST PLAN]\n{plan_text}\n[CONFIG]\n{config}\n"
               f"[THE RECORD]\n{(HERE / 'record_description.md').read_text()}\n"
               f"[WHAT A BACKTEST RECORDS]\n{common_text("backtest_record")}\n"
               f"[HOW A FORECAST IS BUILT]\n{common_text("forecast")}\n"
               f"[HOW THE WORKFLOW MEASURES]\n{common_text("measures")}\n"
               f"This record holds:\n{windows}\nColumns: {', '.join(columns)}\n\n"
               f"Write measure(bars) for this plan.")

    cost, retry = 0.0, ""
    for attempt in range(1, 1 + (1 if args.measure else ATTEMPTS)):
        text, c = (args.measure.read_text(encoding="utf-8"), 0.0) if args.measure else call(args.model, system, request + retry)
        cost += c
        try:
            code = extract_code(text)
            out = run_measure(args.python, record, code)
            check_result(out)
            break
        except ValueError as e:
            print(f"attempt {attempt} refused: {e}")
            retry = f"\n\nYour previous function was refused: {e}. Write measure(bars) again."
    else:
        sys.exit(f"no valid function after {ATTEMPTS} attempts; cost {cost:.4f} USD")

    # The situation check's regime part, by code from the record's columns (common/regime.md, the regime's contract):
    # a strategy acting outside the regime its plan names does not match its plan.
    rc = regime_check(record, plan_text)
    if rc is not None:
        out["regime_check"] = rc
        if not rc["passed"] and out["status"] != "mismatch":
            out["status"] = "mismatch"
            out["decided_by"] = (f"The strategy acts outside the regime its plan names: {pct(rc['share'])} of its active "
                                 f"bars are in {rc['regime']} (90 % needed; the record's regime columns).")

    # The direction check (common/explore_and_check.md): a confirm must point the same way on the check folds alone.
    # In the new data use (the record's data_use.json), the check half (common/data_use.md).
    if out["status"] == "confirmed":
        on, only = check_windows(plan_text, record)
        if only:
            try:
                sub = run_measure(args.python, record, code, only)
            except ValueError:
                sub = None
            agrees, why = direction_check(out, sub)
        else:
            sub, agrees, why = None, None, "no check fold (the plan has none, or the backtest did not run on its folds)"
        new = record_data_use(record) is not None
        if new and why:   # the same words, for the check half
            why = why.replace("on the check folds", f"on {on}").replace("on every fold", "on every window")
        smm = (sub or {}).get("main_measure") or {}
        st = smm.get("statistic")
        where = {"half": on} if new else {"folds": on[len("folds "):]}
        out["direction_check"] = {**where, "agrees": agrees, "why": why,
                                  "main": smm.get("value"), "statistic": st.get("value") if isinstance(st, dict) else None,
                                  "counts": (sub or {}).get("counts")}
        if agrees is False:
            out["status"] = "inconclusive"
            out["decided_by"] = ((f"Confirmed on every window, but the main measure points the other way on {on}, the "
                                  f"years step 7 does not explore: {why}.") if new else
                                 ("Confirmed on every fold, but the main measure points the other way on the check folds "
                                  f"({on[len('folds '):]}), the years step 7 does not explore: {why}."))

    # No effect (common/verdicts.md): the plan's reject rule met, or an unclear result with enough cases whose t in the
    # idea's direction is below 1. Applied here, in code, after the plan's criterion and the direction check.
    ec = effect_check(out, plan_text)
    if ec is not None:
        out["effect_check"] = ec
        if ec["no_effect"]:
            out["status"] = "no effect"
            out["decided_by"] = f"{out['decided_by']} No effect (common/verdicts.md): {ec['why']}."

    d = args.verdicts_dir / plan_id
    d.mkdir(parents=True, exist_ok=True)
    write_atomic(d / "measure.py", code)
    write_atomic(d / "result.json", json.dumps(out, indent=2) + "\n")
    s = None
    if out["status"] != "mismatch":
        hz = re.search(r"Horizon:\s*(\d+)", plan_text)
        s = idea_size(record, int(hz.group(1))) if hz else {"cases": 0, "why": "the plan states no horizon"}
        write_atomic(d / "size.json", json.dumps(s, indent=2) + "\n")
    render(d, plan_id, h, out, plan_path, record, s)
    fit = h.get("fit", "not given")
    if out["status"] == "mismatch":
        rg = f", regime {fmt(out['regime_check']['share'])}" if out.get("regime_check") else ""
        index_line(f"{plan_id}: mismatch: the test does not match its plan (agreement {fmt(out['situation_check']['agreement'])}{rg}) (fit: {fit})")
        print(f"{plan_id}: mismatch (agreement {fmt(out['situation_check']['agreement'])}); cost {cost:.4f} USD, attempts {attempt}")
        return
    mm = out["main_measure"]
    stat = f"; {mm['statistic'].get('name', 'statistic')} {fmt(mm['statistic'].get('value'))}" if isinstance(mm.get("statistic"), dict) else ""
    counts = ", ".join(f"{k} {fmt(v)}" for k, v in out["counts"].items())
    index_line(f"{plan_id}: {out['status']} (fit: {fit}) [main: {fmt(mm.get('value'))}{stat}; {counts}]")
    print(f"{plan_id}: {out['status']} (main {fmt(mm.get('value'))}{stat}; {counts}); cost {cost:.4f} USD, attempts {attempt}")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
