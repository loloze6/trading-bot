"""The replay part step5 (common/replay.md; card: ../../card.md): step 5's verdict of each input book run again on the
windows a setting names, side by side with today's, and the portfolio the held books that stay give (rule 5).

    replay(spec, settings)      the frame's call (../replay.py); spec["setting"] = {"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"}
                                (SETTINGS); the windows read are inside both the setting and spec["chosen_on"]
    VENV_PYTHON reasoning/replay/helper/parts/step5.py SPEC.json --out RESULT.json
                                the decisions alone, not judged (a description: e.g. a setting that reaches the last day,
                                which the frame does not judge: "chosen on the judge part")

What runs: step 5's own `05_verification/helper/make_verdict.py`, unchanged, called as the operator calls it with
`--measure` (the book's saved measure.py: no model call): the measure, `check_result`, the regime check, the direction
check, the effect check, in step 5's order. The setting never reaches the step: it filters the step's input. Step 5
reads a record folder (`<records-root>/<plan id>/<coin>/w*/bars.csv.gz`); the part gives it a copy of the record (links)
holding only the windows inside the setting (a window is inside when its first and last day are). A window's dates are
the record's own: its data use's windows file (`data_use.json`), else the plan's folds in `trading-bot/config/folds.yaml`
(`lib.fold_windows`, the order step 4 names them in).

The bars: when a record's bars are not on this disk (git does not keep them), each window's bars are rebuilt from the
record's committed chart file (`chart_bars.csv.gz`, 04_backtest/card.md: the same rows, the columns coin, window,
timestamp, close, forecast, position, value, and the regime columns when the bars held them), as text, unchanged. A
measure that reads a column the chart file lacks fails there; the book is then not replayed, and the result says why.

Rebuilt bars (`validation/step5_bars.md`): when the environment variable REPLAY_STEP5_BARS names a folder and it holds
`<key>/<plan id>/` (a record step 4 wrote again, unchanged, on the book's plan: `run_backtest.py PLAN --out-root
<folder>/<key>`), the book is read from that record in place of its committed one; its bars are then the record's own.
A book with no rebuilt record is read as before. Today reproduced (below) proves each rebuilt record.

Today reproduced (card rule 2): each book is run first on every window its record holds; its status must equal today's
(its verdict folder's result.json). A book that does not reproduce is not replayed (listed, with both statuses); the
check is false.

The inputs (common/replay.md): every book combine read when the portfolio was built (`orchestration/combine/portfolios/
<research_version>/boxes.csv`), "built from"; else the held books, "held only". Each book's verdict folder is
`05_verification/<run>/verdicts/<plan id>` (the key is `<run>__<plan id>`); its verdict.md names its plan and record.

The decision: confirmed or not. A held book whose replayed status is not confirmed leaves; a setting with no window of a
book gives step 5's own answer, no verdict (not confirmed). The weights of the held books that stay: the portfolio's rule
5 (`reasoning/judge/helper/judge.py`, `rule5`, on `update.cells`, as the judge's `remove`; the rule itself:
`orchestration/combine/helper/combine.py`, `rule5`). A book not held that the
replay confirms is listed, never added (entering needs step 6 and the admission).

Why this cannot leak: the part reads finished records and runs step 5's code on a subset of their windows; it adds no
data and reads no window outside the setting; the frame judges from the day after `chosen_on`.
"""
import argparse, csv, json, os, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
COMMON = STEPS / "common"
JUDGE = STEPS / "reasoning" / "judge" / "helper"
for _p in (COMMON, JUDGE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

BARS_ROOT = "REPLAY_STEP5_BARS"   # the environment variable naming the folder of rebuilt records (<key>/<plan id>/)
MAKE_VERDICT = STEPS / "05_verification" / "helper" / "make_verdict.py"
COMBINE_VERSIONS = STEPS / "orchestration" / "combine" / "portfolios"
CONFIRMED = "confirmed"

# The settings this part takes (plan_test reads them, ast): the windows read are those inside both the setting and
# chosen_on; a setting that reaches past chosen_on's end is refused.
SETTINGS = {
    "from": "first day of the windows (folds) step 5 reads; a date YYYY-MM-DD; its kind: none",
    "to": "last day of the windows (folds) step 5 reads; a date YYYY-MM-DD, not after chosen_on's end; its kind: none",
}


# ---- the inputs ----------------------------------------------------------------------------------------------------
def inputs(portfolio):
    """("built from" | "held only", every input key, the held keys)."""
    f = json.loads(Path(portfolio).read_text())
    held = [s["research"]["key"] for s in f["strategies"]]
    boxes = COMBINE_VERSIONS / str(f.get("research_version")) / "boxes.csv"
    if boxes.exists():
        with open(boxes) as fh:
            keys = {r["key"] for r in csv.DictReader(fh)}
        return "built from", sorted(keys | set(held)), held
    return "held only", sorted(held), held


def book(key):
    """A book's step 5 files: its verdict folder, plan, record, saved measure and today's result."""
    run, pid = key.split("__", 1)
    v = STEPS / "05_verification" / run / "verdicts" / pid
    text = (v / "verdict.md").read_text()
    path = lambda name: STEPS / re.search(rf"^{name}: `steps_cards/(.*?)`", text, re.M).group(1)
    return {"key": key, "id": pid, "verdict": v, "plan": path("Plan"), "record": rebuilt(key, pid) or path("Record"),
            "measure": v / "measure.py", "today": json.loads((v / "result.json").read_text())}


def rebuilt(key, pid):
    """The book's rebuilt record (REPLAY_STEP5_BARS/<key>/<plan id>, when it holds bars), else None."""
    root = os.environ.get(BARS_ROOT)
    r = Path(root) / key / pid if root else None
    return r if r and any(r.glob("*/w*/bars.csv.gz")) else None


# ---- the windows ---------------------------------------------------------------------------------------------------
def window_dates(plan_text, record):
    """{window name: (first day, last day)}: the data use's windows file, else the plan's folds (folds.yaml)."""
    import yaml
    from lib import FOLDS_FILE, fold_windows, record_data_use
    du = record_data_use(record)
    if du:
        wins = json.loads((STEPS / du["windows"]).read_text())
        return {f"w{i}": (w["test"]["start"], w["test"]["end"]) for i, w in enumerate(wins, 1)}
    folds = yaml.safe_load(FOLDS_FILE.read_text())["folds"]
    return {w: (folds[f][i]["start"], folds[f][i]["end"])
            for f, ws in fold_windows(plan_text).items() for i, w in enumerate(ws)}


def inside(dates, setting):
    """The windows whose first and last day are inside the setting."""
    return sorted((w for w, (s, e) in dates.items() if s >= setting["from"] and e <= setting["to"]), key=lambda w: int(w[1:]))


def is_window(p):
    return p.is_dir() and re.fullmatch(r"w\d+", p.name) is not None


def stage(record, dst):
    """A full copy of the record at dst (links), every window with its bars: the record's own, else rebuilt from its
    chart file. Returns (the bars' source, the windows) or (None, why)."""
    import pandas as pd
    record = Path(record)
    own = any(record.glob("*/w*/bars.csv.gz"))
    chart = record / "chart_bars.csv.gz"
    if not own and not chart.exists():
        return None, "no bars on this disk: neither the record's bars nor its chart file"
    dst.mkdir(parents=True)
    for p in record.iterdir():
        if not p.is_dir():
            os.symlink(p, dst / p.name)
            continue
        (dst / p.name).mkdir()
        for q in p.iterdir():
            if own or not is_window(q):
                os.symlink(q, dst / p.name / q.name)
            else:
                (dst / p.name / q.name).mkdir()
                for r in q.iterdir():
                    os.symlink(r, dst / p.name / q.name / r.name)
    if not own:
        cb = pd.read_csv(chart, dtype=str, keep_default_na=False)
        for (coin, w), g in cb.groupby(["coin", "window"], sort=False):
            d = dst / coin / w
            d.mkdir(parents=True, exist_ok=True)
            g.drop(columns=["coin", "window"]).to_csv(d / "bars.csv.gz", index=False,
                                                     compression={"method": "gzip", "compresslevel": 1})
    wins = sorted({p.parent.name for p in dst.glob("*/w*/bars.csv.gz")}, key=lambda w: int(w[1:]))
    return ("the record's bars" if own else "the record's chart file"), wins


def select(full, dst, keep):
    """A copy of the staged record holding only the windows `keep` (links)."""
    dst.mkdir(parents=True)
    for p in full.iterdir():
        if not p.is_dir() or p.is_symlink():
            os.symlink(os.path.realpath(p) if p.is_symlink() else p, dst / p.name)
            continue
        (dst / p.name).mkdir()
        for q in p.iterdir():
            if not is_window(q) or q.name in keep:
                os.symlink(os.path.realpath(q) if q.is_symlink() else q, dst / p.name / q.name)


# ---- step 5, as it is ----------------------------------------------------------------------------------------------
def verdict(b, records_root, out_dir):
    """Step 5's verdict of the book on the record copy `records_root/<plan id>`: (result.json or None, its last line)."""
    r = subprocess.run([sys.executable, str(MAKE_VERDICT), str(b["plan"]), "--python", sys.executable,
                        "--records-root", str(records_root), "--verdicts-dir", str(out_dir), "--measure", str(b["measure"])],
                       capture_output=True, text=True)
    res = out_dir / b["id"] / "result.json"
    last = ((r.stdout.strip() or r.stderr.strip()).splitlines() or ["no output"])[-1][:400]
    return (json.loads(res.read_text()) if res.exists() else None), last


def summary(res):
    """The figures of a verdict, for the decisions: its main measure, t and counts."""
    if res is None:
        return {}
    mm = res.get("main_measure") or {}
    st = mm.get("statistic")
    return {"main": mm.get("value"), "t": st.get("value") if isinstance(st, dict) else None, "counts": res.get("counts")}


def one_book(key, setting_list, tmp):
    """One book: today rerun on every window, then each setting. Returns its record."""
    b = book(key)
    base = Path(tmp) / f"{len(key)}_{abs(hash(key))}"
    full = base / "full" / b["id"]
    source, wins = stage(b["record"], full)
    out = {"key": key, "today": b["today"]["status"]}
    if source is None:
        return {**out, "replayed": False, "why": wins}
    out.update(source=source, windows=len(wins))
    now, last = verdict(b, full.parent, base / "v_today")
    if now is None:
        return {**out, "replayed": False, "why": f"step 5 gave no verdict on every window: {last}"}
    out["today_rerun"] = now["status"]
    if now["status"] != out["today"]:
        return {**out, "replayed": False, "reproduced": False,
                "why": f"today not reproduced: {now['status']} on every window, {out['today']} in its verdict folder"}
    v0, v1 = (b["today"].get("main_measure") or {}).get("value"), (now.get("main_measure") or {}).get("value")
    out["main_difference"] = (abs(v1 - v0) / abs(v0) if isinstance(v0, (int, float)) and isinstance(v1, (int, float)) and v0
                              else (0.0 if v0 == v1 else None))
    dates = window_dates(b["plan"].read_text(), b["record"])
    out["by_setting"] = {}
    for i, (name, s) in enumerate(setting_list):
        keep = [w for w in inside(dates, s) if w in wins]
        if keep == wins:
            res, why = now, "every window of the record is inside the setting"
        elif not keep:
            res, why = None, "no verdict: no window of the record is inside the setting"
        else:
            sel = base / f"s{i}" / b["id"]
            select(full, sel, set(keep))
            res, last = verdict(b, sel.parent, base / f"v{i}")
            why = None if res else f"no verdict: {last}"
        out["by_setting"][name] = {"replayed": res["status"] if res else "no verdict", "windows_read": keep,
                                   **summary(res), **({"why": why} if why and res is None else {})}
    out["replayed"] = True
    return out


def checked(spec):
    """The spec's setting, its names the part's (SETTINGS) and its end inside chosen_on; else SystemExit."""
    bad = sorted(set(spec["setting"]) - set(SETTINGS))
    if bad:
        raise SystemExit(f"replay step5: unknown setting {bad}; the allowed names: {', '.join(SETTINGS)}")
    lo, hi = spec["chosen_on"]
    s = {"from": spec["setting"].get("from", lo), "to": spec["setting"].get("to", hi)}
    if s["to"] > hi:
        raise SystemExit(f"replay step5: the setting ends {s['to']}, after chosen_on's end {hi}: refused")
    return {"from": max(s["from"], lo), "to": min(s["to"], hi)}


def decide(spec, settings, workers=None):
    """Every input book's record (one_book), for each setting: (kind, held, the books' records)."""
    import portfolio_book as pb
    kind, keys, held = inputs(spec.get("portfolio") or pb.LIVE)
    setting_list = [(str(s), checked(spec if s is None else {**spec, "setting": {**spec["setting"], spec["band_on"]: s}}))
                    for s in settings]
    with tempfile.TemporaryDirectory(prefix="replay_step5_") as tmp:
        with ThreadPoolExecutor(workers or os.cpu_count() or 1) as ex:
            books = list(ex.map(lambda k: one_book(k, setting_list, tmp), keys))
    return kind, held, books


def weights_after(spec, held, leaving):
    """The version's weight rule on the held books that stay (judge.weights on update.cells, as the judge's remove)."""
    import judge as jg
    import portfolio_book as pb
    import update as up
    B = pb.Book(jg.ACCOUNT, spec.get("portfolio") or pb.LIVE)
    cells = up.cells(B.rows, list(B.weights))
    return jg.weights(cells, [k for k in B.weights if k not in leaving], B.rows, B.file["research_version"])


def replay(spec, settings):
    """The frame's call (../replay.py): {"inputs", "check", "by_setting"}."""
    kind, held, books = decide(spec, settings)
    done = [b for b in books if b["replayed"]]
    diffs = [b["main_difference"] for b in done if b.get("main_difference") is not None]
    check = {"today_reproduced": all(b.get("reproduced", True) for b in books),
             "today_not_reproduced": sum(b.get("reproduced") is False for b in books),
             "books": len(books), "held": len(held), "replayed": len(done),
             "held_replayed": sum(b["key"] in held for b in done),
             "largest_relative_difference_of_the_main_measure": max(diffs) if diffs else None,
             "sources": {s: sum(b.get("source") == s for b in done) for s in sorted({b.get("source") for b in done})},
             "not_replayed": [{"strategy": b["key"], "held": b["key"] in held, "why": b["why"]} for b in books if not b["replayed"]]}
    by_setting = {}
    for s in settings:
        name = str(s)
        decisions = [{"strategy": b["key"], "held": b["key"] in held, "today": b["today"],
                      "today_rerun_main_difference": b.get("main_difference"), **b["by_setting"][name]} for b in done]
        leaving = [d["strategy"] for d in decisions if d["held"] and d["replayed"] != CONFIRMED]
        entering = [d["strategy"] for d in decisions if not d["held"] and d["today"] != CONFIRMED and d["replayed"] == CONFIRMED]
        p = {"decisions": decisions, "leaving": leaving,
             "not_added": {"books": entering, "why": "a book not held that the replay confirms is listed, not added: "
                                                     "entering needs step 6 and the admission"}}
        if leaving:
            p["weights"] = weights_after(spec, held, leaving)
        by_setting[name] = p
    return {"inputs": kind, "check": check, "by_setting": by_setting}


def main():
    a = argparse.ArgumentParser(description="The step5 part's decisions alone (a description, not judged).")
    a.add_argument("spec")
    a.add_argument("--out", required=True)
    x = a.parse_args()
    t0 = time.time()
    spec = json.loads(Path(x.spec).read_text())
    out = replay(spec, [None])
    res = {"replay": spec, **out, "verdict": "not judged: a description of the decisions",
           "decided_by": "the part alone (parts/step5.py main): no judge", "seconds": round(time.time() - t0, 1)}
    Path(x.out).parent.mkdir(parents=True, exist_ok=True)
    Path(x.out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({"books": out["check"]["books"], "replayed": out["check"]["replayed"],
                      "today_reproduced": out["check"]["today_reproduced"], "seconds": res["seconds"]}))


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
