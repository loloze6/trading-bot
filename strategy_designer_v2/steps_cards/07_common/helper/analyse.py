"""Step 7, one analysis line. The same script for every line (7.a to 7.g); a line is its folder's helper/line.yaml
(id, name, entry condition) and helper/line_prompt.md (its objective, what it looks for, what it proposes).

  python analyse.py LINE_DIR RECORD --plan PLAN.md --briefs-dir DIR --verdicts-dir DIR --checks-dir DIR --python VENV_PY
Options: --out-dir (default: LINE_DIR/analyses), --rounds (default 3), --idea (the tested idea's file; default: found
by the plan's idea id), --model (default: the strongest).

How it runs:
1. The entry condition: the line runs only when step 5's verdict and step 6's check on this backtest meet it.
2. Rounds: a closed-book model call reads the brief, the plan, the verdict, the check and a description of the data
   (no rows), and either writes `explore(data)` or gives its answer. The function runs on the record in a separate,
   isolated process with the venv's Python; its results (aggregates, at most 40 rows each, dates hidden) go back to the
   next call. At most --rounds explorations, then the answer.
3. The answer: findings (each with its numbers), then ideas (each naming the findings it rests on), or "no-ideas".
   Code refuses only a major deviation and sends it back, up to three times.
4. Saves the analysis, one file per idea in step 2's format (with its origin and its why), every exploration and its
   result, and the index line.
"""
import argparse, json, os, re, subprocess, sys, tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import target_box  # noqa: E402  (a run's target box, part of the brief's theme: common/target_box.md)
sys.path.insert(0, str(HERE.parents[1] / "reasoning" / "check" / "helper"))
import in_run  # noqa: E402  (the judge's answer for the lines that read it: reasoning/check/helper/in_run.py)
from lib import step5_answer, call, child_id, first_child_number, write_atomic, header_fields as header, idea_fields, with_common, side_name, CHECK_FOLDS, record_data_use, exploration_windows as explore_view  # noqa: E402  (shared helpers, common/lib.py)
from regime import regime_name  # noqa: E402  (common/regime.py)

ATTEMPTS, MAX_WORDS, ROW_CAP, CHAR_CAP = 3, 300, 40, 15000
DATE = re.compile(r"\b(19|20)\d\d-\d\d(-\d\d)?([ T]\d\d:\d\d(:\d\d)?(\.\d+)?([+-]\d\d:\d\d|Z)?)?\b")

RUNNER = r'''
import glob, gzip, json, os, re, sys
import numpy as np, pandas as pd
record, script, cap_rows, cap_chars = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
only = set(sys.argv[5].split(",")) if len(sys.argv) > 5 and sys.argv[5] else None   # the exploration folds' windows
data = {"bars": {}, "trades": {}, "days": {}}
for coin in sorted(d for d in os.listdir(record) if os.path.isdir(os.path.join(record, d))):
    for f in sorted(glob.glob(os.path.join(record, coin, "w*", "bars.csv.gz")), key=lambda p: int(p.split(os.sep)[-2][1:])):
        if only is not None and f.split(os.sep)[-2] not in only:
            continue
        w = f.split(os.sep)[-2]
        b = regime.with_columns(pd.read_csv(f, low_memory=False), coin, record)   # an older record: its columns in memory
        b["timestamp"] = pd.to_datetime(b["timestamp"], utc=True)
        data["bars"].setdefault(coin, {})[w] = b
        tf = os.path.join(os.path.dirname(f), "trades.json.gz")
        t = pd.DataFrame(json.load(gzip.open(tf, "rt")) if os.path.exists(tf) else [])
        for c in ("entry_time", "exit_time"):
            if c in t:
                t[c] = pd.to_datetime(t[c], utc=True)
        data["trades"].setdefault(coin, {})[w] = t
        s = b.set_index("timestamp")
        day = s.index.floor("D")
        dd = pd.DataFrame({"book_value": s["postRebalance_total_value"].groupby(day).last(), "close": s["close"].groupby(day).last()})
        dd["book_return"] = dd["book_value"].pct_change(); dd["coin_return"] = dd["close"].pct_change()
        data["days"].setdefault(coin, {})[w] = dd.reset_index(names="day")
ns = {}
exec(compile(open(script).read(), script, "exec"), ns)
out = ns["explore"](data)
if not isinstance(out, dict):
    raise SystemExit("explore(data) must return a dict")
parts = []
with pd.option_context("display.max_rows", cap_rows, "display.max_columns", 14, "display.width", 160):
    for k, v in out.items():
        if isinstance(v, (pd.DataFrame, pd.Series)):
            txt = v.head(cap_rows).to_string() + (f"\n... ({len(v)} rows, first {cap_rows} shown)" if len(v) > cap_rows else "")
        else:
            txt = str(v)[:600]
        parts.append(f"## {k}\n{txt}")
print("\n\n".join(parts)[:cap_chars])
'''


def status_of(folder, rid):
    f = folder / rid / "result.json" if folder else None
    return json.loads(f.read_text())["status"] if f and f.exists() else "none"


def failed_of(folder, rid):
    """How many of step 6's measures the check failed (its result.json; None without a check)."""
    f = folder / rid / "result.json" if folder else None
    return sum(m.get("passed") is False for m in json.loads(f.read_text()).get("measures", [])) if f and f.exists() else None


def entry_met(entry, s5, s6, failed=None):
    """A line's entry condition (its line.yaml): step 5's answer in step5_in and not in step5_not_in, step 6's status in
    step6_in, and at most step6_failed_at_most of step 6's measures failed (B12: a repair only when it is close)."""
    entry = entry or {}
    cap = entry.get("step6_failed_at_most")
    return ((not entry.get("step5_in") or s5 in entry["step5_in"]) and (s5 not in entry.get("step5_not_in", []))
            and (not entry.get("step6_in") or s6 in entry["step6_in"])
            and (cap is None or (failed is not None and failed <= cap)))


def data_summary(record, only=None):
    """Coins, windows and rows of this record (only these windows when given), and the bars' columns (names only, no
    values)."""
    import gzip
    lines, cols = [], None
    for coin in sorted(p for p in record.iterdir() if p.is_dir()):
        ws = sorted((w for w in coin.glob("w*/bars.csv.gz") if not only or w.parent.name in only), key=lambda p: int(p.parent.name[1:]))
        if not ws:
            continue
        rows = []
        for w in ws:
            with gzip.open(w, "rt") as f:
                h = f.readline().strip().split(",")
                rows.append(sum(1 for _ in f))
            cols = cols or h
        lines.append(f"{coin}: {len(ws)} windows ({', '.join(w.parent.name for w in ws)}), {sum(rows)} bars")
    keep = [c for c in (cols or []) if not re.match(r"(balances\.|postRebalance_balances\.|debug_approve|debug_execute|confidence|strategy)", c)]
    return "\n".join(lines) + "\nBars columns: " + ", ".join(keep)


def exploration_windows(plan_text, record):
    """The windows step 7 explores (common/explore_and_check.md): the exploration folds' windows, or in the new data use
    the explore half's; every window when the record did not run on its plan's folds or the plan has no exploration
    fold."""
    return explore_view(plan_text, record)[1] or None


def run_explore(python, record, code, only=None):
    with tempfile.TemporaryDirectory() as tmp:
        script, runner = Path(tmp) / "explore.py", Path(tmp) / "runner.py"
        script.write_text(code)
        runner.write_text(f"import sys; sys.path.insert(0, {str(STEPS / 'common')!r}); import regime\n" + RUNNER)   # the record's regime columns
        r = subprocess.run([python, "-I", str(runner), str(record), str(script), str(ROW_CAP), str(CHAR_CAP)]
                           + ([",".join(only)] if only else []), cwd=tmp,
                           capture_output=True, text=True, timeout=1200)
    out = r.stdout if r.returncode == 0 else "The function failed: " + (r.stderr.strip().splitlines() or ["no output"])[-1][:500]
    out = re.sub(r"(/[\w.\-]+)+/([\w.\-]+)", r"\2", out.replace(str(record), "<record>"))   # no folder names reach the model
    return DATE.sub("<date>", out.strip() or "(no output)")


def code_of(text):
    m = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    return m.group(1) if m and "def explore(" in m.group(1) else None


MONTH_YEAR = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\b[^.\n]{0,40}\b(19|20)\d\d\b|\b(19|20)\d\d\b[^.\n]{0,10}\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b|\bQ[1-4][ -]?(19|20)\d\d\b|\b(19|20)\d\d-(0[1-9]|1[0-2])\b")


def no_dates(text):
    if MONTH_YEAR.search(text):
        raise ValueError("a period is named by its months and year; name periods by window (w1, w2, ...) or by year only")


def parse_findings(text):
    no_dates(text)
    f = dict(re.findall(r"^F(\d+):\s*(.+)$", text, re.M))
    if not f:
        raise ValueError("no findings: write them as lines 'F1: ...', each with its numbers")
    for k, v in f.items():
        if len(v.split()) > MAX_WORDS:
            raise ValueError(f"finding F{k} is over {MAX_WORDS} words")
    return {f"F{k}": v.strip() for k, v in f.items()}


COMMON = HERE.parents[1] / "common"   # the workflow's shared definitions (measures, what an idea is)
IDEA_DEFINITION = (COMMON / "idea_definition.md").read_text()


def recorded_cost(record):
    """The cost of a trade (common/measures.md): twice the fee plus the coin's slippage, from each coin's first window
    manifest (config.cost_model), as a share of the value traded; the mean over the record's coins. None if not recorded."""
    import record_files as rf          # the per-period files, loose or packed (common/record_files.py)
    costs = []
    for coin in rf.coins(record):
        m = next(iter(rf.glob(record, f"{coin}/w*/manifest.json")), None)
        cm = (rf.read_json(record, m).get("config") or {}).get("cost_model") if m else None
        if not cm or "fee_bps" not in cm:
            continue
        slip = cm.get("slippage_bps") or {}
        s = slip.get(coin, slip.get("default", 0.0)) if isinstance(slip, dict) else float(slip)
        costs.append(2 * (float(cm["fee_bps"]) + float(s)) / 1e4)
    return sum(costs) / len(costs) if costs else None


def size_and_cost(size_file, record):
    """The idea's size (step 5's size.json) and the cost of a trade the backtest applied, in words, for every line
    (common/measures.md: "The size of an idea", "The cost of a trade")."""
    s = json.loads(size_file.read_text()) if size_file.exists() else None
    cost = recorded_cost(record)
    cost_line = (f"One trade (a buy and a sell) cost this backtest {100 * cost:.2f} % of the value traded (fees and slippage as "
                 f"the backtest applied them)." if cost else "The cost of a trade is not recorded for this backtest.")
    if not s:
        return "The idea's size is not measured for this verdict.\n" + cost_line
    if not s.get("cases"):
        return "The idea's size: no case to measure.\n" + cost_line
    p = lambda v: f"{100 * v:+.2f} %"
    sure = (f" (how sure: t {s['unusual_move_t']:.2f}, the cases of one day taken together, {s['case_days']} days)"
            if s.get("unusual_move_t") is not None else "")
    lines = [f"The idea's size: per case, over its horizon of {s['horizon_bars']} bars, the unusual move is {p(s['unusual_move'])}{sure} "
             f"({s['strength']:.3f} of the coin's usual move over that horizon, {100 * s['usual_move']:.2f} %); the coin's normal "
             f"drift in the case's direction is {p(s['normal_drift'])}; the total move is {p(s['total_move'])}; {s['cases']} cases.",
             cost_line]
    if cost:
        lines.append(f"Per case, the total move is {s['total_move'] / cost:.1f} times that cost and the unusual move "
                     f"{s['unusual_move'] / cost:.1f} times.")
    return "\n".join(lines)


MEASURES = (COMMON / "measures.md").read_text()


import data_coins  # noqa: E402  (the coins with data, from the files: common/data_coins.py; line E37, 2026-12-21)
COINS = set(data_coins.coins())   # the coins a line may name: every coin with a daily file (common/data_available.md)


def data_problems(spec):
    """What a 'instruments: ...; bar: ...; period: ...' line names that is not data: a coin without a daily file
    (common/data_coins.py, the list of common/data_available.md), or a period that is not folds A to D."""
    d = {k: v.strip() for k, v in re.findall(r"(instruments|bar|period)\s*:\s*([^;]+)", spec)}
    if not d.get("instruments") or not d.get("period"):
        return "it needs 'instruments: ...; period: ...' (and 'bar: ...' if not the tested one)"
    coins = [c.strip() for c in d["instruments"].split(",")]
    bad = [c for c in coins if c not in COINS]
    if not re.fullmatch(r"folds? [A-D](, [A-D])*", d["period"]):
        bad.append(f"period '{d['period']}' (write: folds A, B, C, D)")
    return ", ".join(bad)


def parse_ideas(text, findings):
    no_dates(text)
    m = re.search(r"^no-ideas:\s*(.+)$", text, re.M)
    start = re.search(r"(?m)^(idea|same-idea-on):", text)
    blocks = re.split(r"(?m)^(?=idea:|same-idea-on:)", text[start.start():]) if start else []
    ideas = []
    for b in blocks:
        g = {k: v.strip() for k, v in re.findall(r"^(idea|same-idea-on|consequence|name|from|data|regime|side|theme):\s*(.+)$", b, re.M)}
        if not g:
            continue
        if "same-idea-on" in g:   # the tested idea unchanged, on other data: code copies its text
            bad = data_problems(g["same-idea-on"])
            if bad:
                raise ValueError(f"same-idea-on names data that is not available: {bad}; use the data available")
            if not g.get("from"):
                raise ValueError("a same-idea-on block names the findings it rests on, in 'from: F1, F3'")
            g["refs"] = re.findall(r"F\d+", g["from"])
            missing = [r for r in g["refs"] if r not in findings]
            if not g["refs"] or missing:
                raise ValueError("a same-idea-on block rests on findings that exist, in 'from: F1, F3'")
            ideas.append(g)
            continue
        if g.get("regime") and g["regime"].lower() != "none" and not regime_name(g["regime"]):
            raise ValueError(f"the regime line names a regime (its trend, its agitation, or both), or is left out: {g['regime']!r}")
        if not side_name(g.get("side")):      # what the idea bets (common/idea_definition.md): refused when missing or unknown
            raise ValueError(f"every idea has a side line saying what it bets: long, short or both: {g.get('side', '(no side line)')!r}")
        for k in ("idea", "consequence", "from"):
            if not g.get(k):
                raise ValueError(f"an idea block has no '{k}' line")
            if len(g[k].split()) > MAX_WORDS:
                raise ValueError(f"an idea's '{k}' is over {MAX_WORDS} words")
        refs = re.findall(r"F\d+", g["from"])
        if not refs:
            raise ValueError("every idea names the findings it rests on, in 'from: F1, F3'")
        missing = [r for r in refs if r not in findings]
        if missing:
            raise ValueError(f"an idea rests on findings that do not exist: {', '.join(missing)}")
        g["refs"] = refs
        ideas.append(g)
    if not ideas and not m:
        raise ValueError("give the ideas, or one line 'no-ideas: <why>'")
    return ideas, (m.group(1).strip() if m and not ideas else None)


def is_discovery(g):
    """An idea its line marked off the brief's theme (`theme: discovery`, lines 7.e and 7.g; common/theme.md)."""
    return (g.get("theme") or "").strip().lower().startswith("discovery")


def discovery_source(g, mk, line, rid, h, why):
    """A discovery written as a source for step 1 (topic 50): the pattern, where it was seen, what it rests on. Step 1
    writes the brief (its theory, in its own words, without the numbers); step 2 its first ideas."""
    seen = f"{mk.get('bar', '1d')} bars of {mk.get('instruments', 'the core coins')}" + (f", in a {mk['regime']} market" if mk.get("regime") else "")
    return ("A pattern found in a backtest, off the theme of the brief that backtest tested: a theory of its own, to be "
            "researched from its first ideas.\n\n"
            f"The pattern: {g['idea']}\nWhat it would mean for a trader: {g['consequence']}\nSeen on: {seen}.\n"
            f"Found by: line {line['id']} {line['name']}, in backtest {rid} (idea {h.get('idea', '')}, brief {h.get('brief', '')}).\n"
            f"What it rests on:{why}\n")


def regime_map():
    """The regime map as the research keeps it (common/regime.md; written with the similarity register), for a
    line prompt's {{REGIME_MAP}} (lines 7.e and 7.g: next steps 1q, the operator 2026-11-25)."""
    f = HERE.parents[1] / "orchestration" / "ideas_similarities_check" / "register" / "REGIME_MAP.md"
    return f.read_text() if f.exists() else "(no regime map yet: no proven and profitable strategy is in the register)"


def slug(s, n=8):
    w = re.findall(r"[a-z0-9]+", s.lower())[:n]
    return "-".join(w) or "idea"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("line_dir", type=Path)
    a.add_argument("record", type=Path)
    a.add_argument("--plan", type=Path, required=True)
    a.add_argument("--briefs-dir", type=Path, required=True)
    a.add_argument("--verdicts-dir", type=Path, required=True)
    a.add_argument("--checks-dir", type=Path, required=True)
    a.add_argument("--idea", type=Path, help="the tested idea's file (default: found by the plan's idea id)")
    a.add_argument("--python", required=True)
    a.add_argument("--out-dir", type=Path)
    a.add_argument("--rounds", type=int, default=3)
    a.add_argument("--model", default="claude-opus-5-5")
    args = a.parse_args()

    line_dir, record = args.line_dir.resolve(), args.record.resolve()
    line = yaml.safe_load((line_dir / "helper" / "line.yaml").read_text())
    rid = record.name
    out_dir = (args.out_dir or line_dir / "analyses").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    index_path = out_dir / "INDEX.md"

    def index_line(text):
        lines = [l for l in (index_path.read_text().splitlines() if index_path.exists() else []) if not l.startswith(rid + ":")]
        write_atomic(index_path, "".join(l + "\n" for l in sorted(lines + [text])))

    # step 5's answer as read today (common/verdicts.md: an old "rejected" is "no effect")
    s5, s6 = step5_answer(status_of(args.verdicts_dir.resolve(), rid)), status_of(args.checks_dir.resolve(), rid)
    failed = failed_of(args.checks_dir.resolve(), rid)
    if not entry_met(line.get("entry"), s5, s6, failed):
        cap = (line.get("entry") or {}).get("step6_failed_at_most")
        more = f"; {failed} of step 6's measures failed, at most {cap}" if cap is not None else ""
        index_line(f"{rid}: not run: entry condition not met (step 5: {s5}; step 6: {s6}{more})")
        print(f"{line['id']} {rid}: not run (step 5: {s5}; step 6: {s6}{more})")
        return

    plan_text = args.plan.read_text()
    h = header(plan_text)
    brief_file = args.briefs_dir / f"{h.get('brief', '')}.md"
    brief = brief_file.read_text() if brief_file.exists() else "(not found)"
    config = args.plan.with_name(args.plan.stem + "_config.json")
    verdict = (args.verdicts_dir / rid / "verdict.md")
    check = (args.checks_dir / rid / "check.md")
    no_paths = lambda f: "".join(l for l in f.read_text().splitlines(True) if not re.match(r"(Plan|Record|Measure|Rule):", l))
    idea_file = args.idea or next(iter(sorted(HERE.parents[1].glob(f"**/{h.get('idea', '')}.md"))), None)
    idea_text = idea_fields(idea_file.read_text()) if idea_file and idea_file.exists() else "(not found)"
    only = exploration_windows(plan_text, record)
    seen = explore_view(plan_text, record)[0]
    explore_note = ((f"Your explorations see {seen} of this backtest only (windows {only[0]} to {only[-1]}); the later "
                     "windows (the check half) are kept to check the ideas you propose (common/explore_and_check.md): "
                     "step 5 judges an idea on every window and requires it to point the same way on those it does not show you.")
                    if only and record_data_use(record) else
                    (f"Your explorations see {seen} of this backtest only (windows {only[0]} to {only[-1]}); "
                     f"folds {', '.join(CHECK_FOLDS)} are kept to check the ideas you propose (common/explore_and_check.md): "
                     "step 5 judges an idea on every fold and requires it to point the same way on those it does not show you.")
                    if only else "Your explorations see every window of this backtest.")
    brief += target_box.theme_note(args.plan.resolve().parents[1].name)   # the run's box (empty without one)
    brief += in_run.note(args.plan.resolve().parents[1].name, rid, line_dir.name)   # the judge (7.d; empty otherwise)
    context = (f"[THE BRIEF]\n{brief}\n[THE IDEA THAT WAS TESTED]\n{idea_text}\n[THE TEST PLAN]\n{plan_text}\n[ITS CONFIG]\n{config.read_text() if config.exists() else '(none)'}\n"
               f"[THE VERDICT ON THE IDEA (step 5)]\n{no_paths(verdict) if verdict.exists() else s5}\n"
               f"[THE CHECK OF THE BOOK (step 6)]\n{no_paths(check) if check.exists() else s6}\n"
               f"[THE SIZE OF THE IDEA AND THE COST OF A TRADE]\n{size_and_cost(args.verdicts_dir / rid / 'size.json', record)}\n"
               f"[THE DATA]\n{(HERE / 'data_description.md').read_text()}\n{explore_note}\n[WHAT A BACKTEST RECORDS]\n{(COMMON / 'backtest_record.md').read_text()}\nThis backtest holds:\n{data_summary(record, only)}\n")
    line_prompt = with_common((line_dir / "helper" / "line_prompt.md").read_text().replace("{{REGIME_MAP}}", regime_map()))
    system = ((HERE / "common_rules.md").read_text() + "\n[HOW THE WORKFLOW MEASURES]\n" + MEASURES + "\n" + line_prompt + "\n"
              + (HERE / "output_one_call.md").read_text()
              ).replace("{{IDEA_DEFINITION}}", IDEA_DEFINITION)
    system = with_common(system)

    d = out_dir / rid
    (d / "exploration").mkdir(parents=True, exist_ok=True)
    cost, transcript, rounds_used, retry = 0.0, "", 0, ""
    for step in range(1, args.rounds + 1 + ATTEMPTS):
        last = rounds_used >= args.rounds
        ask = ("Give your answer now: no more exploration." if last else
               f"Round {rounds_used + 1} of at most {args.rounds}: explore, or give your answer.")
        text, c = call(args.model, system, context + transcript + "\n" + ask + retry)
        cost += c
        code = code_of(text)
        if code and not last:
            rounds_used += 1
            result = run_explore(args.python, record, code, only)
            write_atomic(d / "exploration" / f"round_{rounds_used}.py", code)
            write_atomic(d / "exploration" / f"round_{rounds_used}_result.txt", result + "\n")
            transcript += f"\n[EXPLORATION, ROUND {rounds_used}]\n```python\n{code}```\n[ITS RESULT]\n{result}\n"
            retry = ""
            continue
        try:
            findings = parse_findings(text)
            ideas, none_why = parse_ideas(text, findings)
            break
        except ValueError as e:
            print(f"answer refused: {e}")
            retry = f"\n\nYour previous answer was refused: {e}. Give your answer again, in the format."
    else:
        sys.exit(f"no valid answer; cost {cost:.4f} USD")

    # Save: the analysis, one file per idea (a discovery: one source file for step 1, topic 50), the index line.
    market = {k: h[f"data-{k}"] for k in ("instruments", "bar", "period") if h.get(f"data-{k}")}
    letter = line["id"].split(".")[1]
    (d / "ideas").mkdir(exist_ok=True)
    names, found = [], []
    tested = {f: (re.search(rf"^{f}:\s*(.+)$", idea_text, re.M) or [None, ""])[1].strip() for f in ("Idea", "Consequence")}
    tested_regime = regime_name(header(idea_text).get("regime"))
    # the tested idea's own side, for the same idea on other data (None for an idea written before the side line)
    tested_side = side_name(header(idea_file.read_text()).get("side")) if idea_file and idea_file.exists() else None
    du = record_data_use(record)
    if du:      # the new data use: the backtest ran on the run's research coins, whatever the plan names (common/data_use.md)
        market["instruments"] = ", ".join(du["research_coins"])
    # the run's other analyses by this line: numbering goes on after their ideas of the same parent (topic 46)
    others = [f.stem for f in out_dir.glob("*/*/*.md") if f.parent.name in ("ideas", "discoveries")
              and f.parent.parent != d and f.name != "INDEX.md"]
    start = first_child_number(h.get('idea', rid), letter, others)
    for i, g in enumerate(ideas or [], start):
        if "same-idea-on" in g:
            g["idea"], g["consequence"], g["data"] = tested["Idea"], tested["Consequence"], g["same-idea-on"]
            g.setdefault("name", "same idea on other data")
            g["regime"] = tested_regime             # the tested idea's regime, unchanged
            g["side"] = tested_side                   # and its side
        mk = dict(market)
        for k, v in re.findall(r"(instruments|bar|period)\s*:\s*([^;]+)", g.get("data", "")):
            mk[k] = v.strip()
        if regime_name(g.get("regime")):
            mk["regime"] = regime_name(g["regime"])
        if side_name(g.get("side")):
            mk["side"] = side_name(g["side"])
        iid = child_id(h.get('idea', rid), letter, i, slug(g.get('name') or g['idea']))   # topic 46
        why = "".join(f"\n- {r}: {findings[r]}" for r in g["refs"])
        if is_discovery(g):          # off the brief's theme: a theory of its own, for step 1 (common/theme.md)
            (d / "discoveries").mkdir(exist_ok=True)
            write_atomic(d / "discoveries" / f"{iid}.md", DATE.sub("<date>", discovery_source(g, mk, line, rid, h, why)))
            found.append((iid, g))
            continue
        body = ("---\n" + f"brief: {h.get('brief', '')}\nsource-idea: {h.get('idea', '')}\nline: {line['id']} {line['name']}\n"
                f"backtest: {rid}\n" + "".join(f"{k}: {v}\n" for k, v in mk.items()) + "---\n"
                f"Idea: {g['idea']}\nConsequence: {g['consequence']}\nWhy:{why}\n")
        write_atomic(d / "ideas" / f"{iid}.md", DATE.sub("<date>", body))
        names.append((iid, g))
    fl = "\n".join(f"- **{k}:** {v}" for k, v in findings.items())
    il = "\n".join(f"- `{n}` (from {', '.join(g['refs'])}): {g['idea']}" for n, g in names) or f"- No ideas: {none_why or 'every idea is a discovery'}"
    dl = "\n".join(f"- `{n}` (from {', '.join(g['refs'])}): {g['idea']}" for n, g in found)
    md = (f"---\nline: {line['id']} {line['name']}\nbacktest: {rid}\nidea tested: {h.get('idea', '')}\n"
          f"step 5: {s5}\nstep 6: {s6}\nmode: one call\n"
          f"explorations: {rounds_used}\ncost: {cost:.4f} USD\n---\n## Findings\n{fl}\n\n## Ideas\n{il}\n\n"
          + (f"## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)\n{dl}\n\n" if found else "")
          + f"Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.\n")
    write_atomic(d / "analysis.md", DATE.sub("<date>", md))
    write_atomic(d / "result.json", DATE.sub("<date>", json.dumps({"line": line["id"], "backtest": rid, "step5": s5, "step6": s6,
                                                "explorations": rounds_used, "cost": cost,
                                                "findings": findings, "ideas": [{k: v for k, v in g.items()} for g in ideas or []],
                                                "idea_ids": [n for n, _ in names], "discovery_ids": [n for n, _ in found],
                                                "no_ideas": none_why}, indent=2)) + "\n")
    more = f", {len(found)} discoveries" if found else ""
    index_line(f"{rid}: {len(names)} ideas{more} ({rounds_used} explorations)" if names or found else f"{rid}: no ideas: {none_why}")
    print(f"{line['id']} {rid}: {len(findings)} findings, {len(names)} ideas{more}, {rounds_used} explorations; cost {cost:.4f} USD")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
