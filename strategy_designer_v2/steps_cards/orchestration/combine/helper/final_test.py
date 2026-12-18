"""combine, step 12 of common/data_use.md (card: ../card.md, "The final test"): a ready version's strategies,
unchanged, on the final coins, once; a report; the operator decides go or no-go.

  python3 orchestration/combine/helper/final_test.py VERSION [VERSION ...] --python VENV_PYTHON

Refuses, before anything is written, unless the version is ready (its measures.json, step 11), no final test was made
for the current final group (`common/coins.py`, FINAL), every strategy is in the register, and every strategy's plan
and step 5's measure.py are found as step 9 finds them (`common_record.find_plan`). Then, in this order:
1. The record, written before any run: `../final_tests/<group>.json` (the group, the version, the version's commit,
   this commit, each strategy's plan, the measures expected, the start time, status "started"). Its existence marks the
   group used: a second call is refused, whatever happened to the first (a run that fails does not give the group back).
2. Each of the version's strategies, its plan unchanged, on each final coin, over the windows of
   `04_backtest/windows/research_2016.json` whose start is past the coin's first 90 days (the same windows and rule as
   step 9's common record; the designer, 2026-11-26): one call to step 9's runner, `common_record.backtest` (one runner
   for steps 9 and 12), then step 4's chart files. The record: `04_backtest/<run>/<group>/backtests/<plan id>/`.
3. The portfolio at the version's weights against holding the same coins (step 11's measure), and the report in
   `../final_tests/<group>/`: (a) step 6's checks on the portfolio on the final coins, (b) the portfolio's analysis on
   the final records (parts 1 to 4, `analysis/`), (c) step 6's checks on the portfolio coins, beside (a)
   (`report.md`). The workflow's bar (Sharpe above 0 and above holding's) is shown as information; the record's
   `decision` is left empty for the operator, who fills it by hand. Written in the record (status "done"), in the
   version's measures.json (`final_test`) and in its INDEX line.
It starts nothing else: no run, no research loop; the final group is redrawn after it by step 13 (the card).
Why this cannot leak: the version, its strategies and its weights are fixed before the run and written in the record;
nothing read here changes them; each bar's decision is the engine's, on data up to that bar's close.
"""
import argparse, json, math, subprocess, sys
from pathlib import Path
import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import addition as ad  # noqa: E402  (the windows by number, common/period.md)
sys.path.insert(0, str(cb.STEPS / "common"))
import coins  # noqa: E402
sys.path.insert(0, str(cb.STEPS / "orchestration" / "common_record" / "helper"))
import common_record as cr  # noqa: E402  (step 9's runner and plan finder, used unchanged for step 12)
sys.path.insert(0, str(cb.STEPS / "06_profitability" / "helper"))
import check_profitability as cp  # noqa: E402  (step 6's measures, `judge`)
sys.path.insert(0, str(cb.STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as ap  # noqa: E402  (the portfolio's analysis)

MARKS = cb.FUNC / "final_tests"
RULE = cb.STEPS / "06_profitability" / "helper" / "rule.yaml"
BAR = "Sharpe after costs above 0 and above holding's (step 11's bar, on the final coins)"
DECIDES = "result; the operator decides go or no-go"


def group(coin_list=None):
    """The final group's name: its coins, in coins.py's order (`coin_list`: coins standing in for it, in a proof)."""
    return "final_" + "-".join(coin_list or coins.FINAL)


def mark(coin_list=None):
    return MARKS / f"{group(coin_list)}.json"


def plans(version):
    """Each strategy's plan and step 5's measure.py, found as step 9 finds them (common_record.find_plan): {key: (plan,
    measure, the runs matched)}, and {key: why} for those not found."""
    port = json.loads((cb.FUNC / "portfolios" / version / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    found, missing = {}, {}
    for b in port["books"]:
        r = rows[b["key"]]
        try:
            found[b["key"]] = cr.find_plan(r["run"], r["id"], cb.STEPS)
        except cr.Refused as e:
            missing[b["key"]] = str(e)
    return found, missing


def refusal(version, coin_list=None):
    """Why the final test cannot be made for this version now, or None. Every refusal is before the mark."""
    m = cb.FUNC / "portfolios" / version / "measures.json"
    if not m.exists():
        return f"{version} has no measures.json: not a version built by update.py"
    if json.loads(m.read_text()).get("ready") is not True:
        return f"{version} is not ready for the final test (step 11)"
    if mark(coin_list).exists():
        return (f"a final test was already made for the final group {group(coin_list)} ({mark(coin_list).name}): one "
                "test per group")
    keys = {r["key"] for r in json.loads((cb.REG / "books.json").read_text())}
    out = [b["key"] for b in json.loads((m.parent / "portfolio.json").read_text())["books"] if b["key"] not in keys]
    if out:     # before the mark: a strategy the run cannot read would use the group and stop half-way
        return (f"{version} holds {len(out)} strategies no longer in the register (a result of another regime than the "
                f"one in force, common/regime.md): {', '.join(out)}")
    _, missing = plans(version)
    if missing:  # the same: a plan not found at run time would stop the test half-way, the group used
        return (f"{version}: the plan of {len(missing)} strategies cannot be found as step 9 finds it "
                f"(common_record.find_plan): " + "; ".join(missing.values()))
    return None


def run_book(r, plan, python, coin_list=None, data=coins.DATA):
    """One strategy, its plan unchanged, on every final coin over step 9's windows (common_record.backtest, the same
    runner and the same count of usable windows as the common record: common/data_use.md, section 3), then its chart
    file. Returns the coins that gave bars."""
    coin_list = coin_list or coins.FINAL
    dest = up.record_dir(r, group(coin_list))
    windows = json.loads(Path(coins.WINDOWS).read_text())
    cr.backtest(plan, python, dest, windows, coin_list, usable=lambda c, start: coins.usable(c, start, data=data),
                data=data)
    subprocess.run([sys.executable, cb.STEPS / "04_backtest/helper/chart_files.py", dest])
    chart = dest / "chart_bars.csv.gz"
    return sorted(pd.read_csv(chart).coin.unique()) if chart.exists() else []


def bar_met(m):
    """The workflow's bar (information, not a decision): Sharpe above 0 and above holding's, read on the unrounded
    Sharpes (step 11's measure: `above_0`, `ready`), never on the rounded ones the file shows."""
    return bool(m.get("this version") and m.get(up.HOLDING) and m.get("above_0") and m.get("ready"))


# --- the report (the card, "The final test") ---------------------------------------------------------------------

def trades(record):
    """A record's trades, a close forced on a window's last bar not counted (step 6's count), from its chart files."""
    t, b = record / "chart_trades.csv.gz", record / "chart_bars.csv.gz"
    if not t.exists() or not b.exists():
        return 0
    t = pd.read_csv(t, usecols=["coin", "window", "exit_time"])
    last = pd.read_csv(b, usecols=["coin", "window", "timestamp"]).groupby(["coin", "window"]).timestamp.last()
    end = pd.to_datetime(last.reindex(pd.MultiIndex.from_frame(t[["coin", "window"]])).to_numpy(), utc=True)
    return int((pd.to_datetime(t.exit_time, utc=True).to_numpy() != end).sum())


def portfolio_checks(weights, rows, records, data=None):
    """Step 6's checks on the portfolio taken as one book (06_profitability/card.md, "On a portfolio"): its daily
    returns at its weights on every day it has one, holding on the same days, the windows of research_2016.json by
    number, every strategy's trades over the portfolio's coin-days. None when it has no return."""
    used = up.coin_days(weights, rows, records)
    if used is None:
        return None
    day, _ = cb.portfolio(weights, rows, records)
    hold = up.holding(weights, rows, records, data)
    same = day.index.intersection(hold.index)
    day, hold = day.loc[same], hold.loc[same]
    win = ad.window_of(same)
    book = {int(w): day[(win == w).to_numpy()] for w in sorted(win.dropna().unique())}
    held = {w: hold[(win == w).to_numpy()] for w in book}
    n_trades = sum(trades(up.record_dir(rows[k], records)) for k in weights)
    coin_days = int(used.get_level_values("day").isin(same).sum())
    rule = yaml.safe_load(RULE.read_text())
    checks, r, h, loo = cp.judge(book, held, n_trades, coin_days, rule)
    st = cb.stats(day)
    return {"records": records, "checks": checks, "all_passed": all(x["passed"] for x in checks),
            "informative": {"yearly": st["yearly"], "worst_fall": st["worst_fall"],
                            "daily_standard_deviation": float(pd.Series(r).std()), "holding_sharpe": cp.sharpe(h),
                            up.AT_FALL: up.at_fall(day), "worst_window_left_out": f"w{min(loo, key=loo.get)}",
                            "days": int(len(day)), "coin_days": coin_days, "trades": n_trades, "windows": len(book),
                            "coins": sorted(set(used.get_level_values("coin")))}}


def fmt(x):
    return "" if x is None else ("inf" if isinstance(x, float) and math.isinf(x) else
                                 f"{x:.4g}" if isinstance(x, float) else str(x))


def report_text(rec, an):
    """report.md: the result, the workflow's bar as information, (a) and (c) side by side, (b)'s weak windows."""
    final, base = rec["report"]["final_coins"], rec["report"]["portfolio_coins"]
    m, g = rec["result"], rec["group"]
    v, h = m["this version"], m[up.HOLDING]
    out = [f"# The final test of {rec['version']} on {g} (`orchestration/combine/card.md`, \"The final test\")", "",
           f"**{DECIDES}.** The operator's decision: `{rec['decision']['go_or_no_go'] or 'not yet written'}` "
           f"(the record `final_tests/{g}.json`, field `decision`, filled by hand).", "",
           f"Coins: {', '.join(rec['coins'])}. Strategies: {len(rec['books'])}, at the version's weights.", ""]
    if v:
        out += [f"- The portfolio: Sharpe {v['sharpe']}, yearly {v['yearly']:+.1%}, worst fall {v['worst_fall']:.1%}; "
                f"holding the same coins (equal weight, the same days): Sharpe {h['sharpe']}, yearly {h['yearly']:+.1%}.",
                f"- The workflow's bar, information only ({BAR}): **{'met' if rec['workflow_bar']['met'] else 'not met'}**.", ""]
    else:
        out += ["- No bars on the final coins: nothing to measure.", ""]
    out += ["## (a) and (c): step 6's checks on the portfolio (`06_profitability/card.md`, \"On a portfolio\")", "",
            "| Measure | Bar | (a) final coins | passed | (c) portfolio coins | passed |", "|---|---|---|---|---|---|"]
    rows_c = {x["measure"]: x for x in (base or {}).get("checks", [])}
    for x in (final or {}).get("checks", []) or [dict(y, value=None, passed=None) for y in rows_c.values()]:
        y = rows_c.get(x["measure"], {})
        yn = lambda p: "" if p is None else ("yes" if p else "no")
        out.append(f"| {x['label']} | {x['comparison']} {fmt(x['threshold'])} | {fmt(x['value'])} | {yn(x['passed'])} "
                   f"| {fmt(y.get('value'))} | {yn(y.get('passed'))} |")
    out += ["", "| Informative | (a) final coins | (c) portfolio coins |", "|---|---|---|"]
    fi, bi = (final or {}).get("informative", {}), (base or {}).get("informative", {})
    for k in ("yearly", "worst_fall", "daily_standard_deviation", "holding_sharpe", up.AT_FALL, "worst_window_left_out",
              "days", "coin_days", "trades", "windows"):
        show = lambda d: (f"{d[k]['yearly']:+.1%} (x {d[k]['scale']})" if k == up.AT_FALL and d.get(k) else
                          f"{d[k]:+.1%}" if k in ("yearly", "worst_fall") and d.get(k) is not None else fmt(d.get(k)))
        out.append(f"| {k.replace('_', ' ')} | {show(fi)} | {show(bi)} |")
    out += ["", f"Coins: (a) {len(fi.get('coins', []))}, (c) {len(bi.get('coins', []))}.", "",
            "## (b) The portfolio's analysis on the final records (`analysis/analysis.md`)", ""]
    if an:
        weak = [p for p in an["periods"] if p["weak"]]
        out += [f"Weak windows (step 6's Sharpe and Calmar on the window): {len(weak)} of {len(an['periods'])}: "
                + (", ".join(ap.wname(p["window"]) for p in weak) or "none") + ".",
                "The windows, the contributions by box and side, by kind of idea, and the crossings: `analysis/`. The "
                f"version on the portfolio coins: `orchestration/portfolio_analysis/{rec['version']}/analysis.md`."]
    else:
        out += ["Not made: no bars on the final coins."]
    out += ["", "## After the test", "", "Step 13 (`common/data_use.md`): the final group is redrawn by `common/coins.md`'s "
            "rule with a new seed, by the operator or on the operator's go. The research does not restart by itself."]
    return "\n".join(out) + "\n"


def final_test(version, python, run_book=run_book, coin_list=None, data=None):
    """Step 12. `coin_list`: the coins standing in for the final group in a proof (by default coins.FINAL); `data`:
    the coins' daily files (by default the box reader's)."""
    why = refusal(version, coin_list)
    if why:
        sys.exit(f"final test refused: {why}")
    g = group(coin_list)
    folder = cb.FUNC / "portfolios" / version
    port = json.loads((folder / "portfolio.json").read_text())
    measures = json.loads((folder / "measures.json").read_text())
    weights = {b["key"]: b["weight"] for b in port["books"]}
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    found, _ = plans(version)
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=cb.STEPS).stdout.strip()
    rec = {"group": g, "coins": list(coin_list or coins.FINAL), "version": version, "version_commit": port.get("commit"),
           "commit": sha, "started_utc": cb.utc_now(), "status": "started",
           "books": weights,
           "plans": {k: {"plan": str(Path(p).relative_to(cb.STEPS)), "measure": str(Path(me).relative_to(cb.STEPS)),
                         **({"found_in": hits} if hits else {})} for k, (p, me, hits) in found.items()},
           "measures_expected": {"what": f"the version's daily Sharpe after costs on the final coins, against {up.HOLDING}; "
                                         "step 6's checks on the portfolio; the portfolio's analysis (parts 1 to 4)",
                                 "days": "the windows of research_2016.json past each coin's first 90 days (as step 9)",
                                 "workflow_bar": BAR + "; information, the operator decides",
                                 "step 11 on the portfolio coins": measures.get("portfolio_coins")},
           "decision": {"go_or_no_go": None, "by": None, "date": None, "why": None}}
    MARKS.mkdir(parents=True, exist_ok=True)
    cb.write_atomic(mark(coin_list), json.dumps(rec, indent=1))           # before any run: the group is used from here
    ran = {k: run_book(rows[k], found[k][0], python, coin_list) for k in weights}
    bars = any(ran.values())
    m = up.measure(weights, rows, g, data) if bars else {"this version": None, up.HOLDING: None}
    met = bar_met(m)
    m.pop("ready", None); m.pop("above_0", None)
    out = MARKS / g
    an = ap.analyse(version, steps=cb.STEPS, out_dir=out / "analysis", records=g) if bars else None
    rec.update({"status": "done", "finished_utc": cb.utc_now(), "coins_with_bars": ran, "result": m,
                "workflow_bar": {"rule": BAR, "met": met, "decides": "nothing: information"},
                "says": DECIDES,
                "report": {"final_coins": portfolio_checks(weights, rows, g, data) if bars else None,
                           "portfolio_coins": portfolio_checks(weights, rows, up.COMMON, data),
                           "analysis": str((out / "analysis").relative_to(cb.STEPS)) if an else None,
                           "text": str((out / "report.md").relative_to(cb.STEPS))},
                "after": "step 13: the final group is redrawn (common/coins.md, a new seed) by the operator or on the "
                         "operator's go; the research does not restart by itself"})
    out.mkdir(parents=True, exist_ok=True)
    cb.write_atomic(out / "report.md", report_text(rec, an))
    cb.write_atomic(mark(coin_list), json.dumps(rec, indent=1, default=float))
    measures["final_test"] = {"record": str(mark(coin_list).relative_to(cb.STEPS)), "says": DECIDES,
                              "workflow_bar_met": rec["workflow_bar"]["met"], **m}
    cb.write_atomic(folder / "measures.json", json.dumps(measures, indent=1))
    idx = up.PORTFOLIOS / "INDEX.md"
    v = m["this version"]
    said = (f"Sharpe {v['sharpe']} (holding {m[up.HOLDING]['sharpe']}); the workflow's bar "
            f"{'met' if rec['workflow_bar']['met'] else 'not met'}; the operator decides" if v
            else "no bars on the final coins; the operator decides")
    lines = [l.rsplit("|", 2)[0] + f"| {g}: {said} |" if l.startswith(f"| {version} |") else l
             for l in idx.read_text().splitlines()]
    cb.write_atomic(idx, "\n".join(lines) + "\n")
    return rec


def resumable(versions, expected, coin_list=None):
    """Whether a several-version test of this group may be continued (2026-12-18, after a machine restart stopped one
    at its first strategy): its record still "started", the same versions in the same order, the same expected
    outcomes, and no result written in it. The same fixed run, continued; nothing read from it can have chosen it."""
    if not mark(coin_list).exists():
        return False
    r = json.loads(mark(coin_list).read_text())
    return (r.get("status") == "started" and r.get("versions") == list(versions) and r.get("expected_outcomes") == expected
            and not any("result" in v for v in r.get("by_version", {}).values()))


def final_test_versions(versions, python, run_book=run_book, coin_list=None, data=None, expected=None, resume=False):
    """Step 12 for several versions named before the run, once for the group (2026-12-18; the operator, 2026-12-17,
    on comparing today's rules and the new rule: "Still ok to test it also on new draw as well"): one record for the
    group, written before any run, listing every version (`versions`) and each one's strategies, weights and plans;
    each strategy run once on the final coins (a strategy two versions hold has one record); then, per version, the
    same measures, report and analysis as a single version's (`final_tests/<group>/<version>/`), its measures.json and
    its INDEX line. The group is used by the call, as by a single version's: no version can be added after."""
    if resume and not resumable(versions, expected, coin_list):
        sys.exit("final test refused: --resume needs this group's record still started, with the same versions, the "
                 "same expected outcomes and no result")
    for v in versions:
        why = refusal(v, coin_list)
        if why and not (resume and why.startswith("a final test was already made")):
            sys.exit(f"final test refused: {why}")
    if len(set(versions)) != len(versions):
        sys.exit("final test refused: a version named twice")
    g = group(coin_list)
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=cb.STEPS).stdout.strip()
    per, found_all = {}, {}
    for v in versions:
        folder = cb.FUNC / "portfolios" / v
        port = json.loads((folder / "portfolio.json").read_text())
        found, _ = plans(v); found_all.update(found)
        per[v] = {"version_commit": port.get("commit"), "rule_set": port.get("rule_set", "today"),
                  "books": {b["key"]: b["weight"] for b in port["books"]},
                  "step 11 on the portfolio coins": json.loads((folder / "measures.json").read_text()).get("portfolio_coins")}
    rec = {"group": g, "coins": list(coin_list or coins.FINAL), "versions": list(versions), "commit": sha,
           "started_utc": cb.utc_now(), "status": "started", "by_version": per,
           "plans": {k: {"plan": str(Path(p).relative_to(cb.STEPS)), "measure": str(Path(me).relative_to(cb.STEPS)),
                         **({"found_in": hits} if hits else {})} for k, (p, me, hits) in found_all.items()},
           "measures_expected": {"what": f"each version's daily Sharpe after costs on the final coins, against {up.HOLDING}; "
                                         "step 6's checks on each portfolio; each portfolio's analysis (parts 1 to 4)",
                                 "days": "the windows of research_2016.json past each coin's first 90 days (as step 9)",
                                 "workflow_bar": BAR + "; information, the operator decides"},
           "expected_outcomes": expected,
           "decision": {"go_or_no_go": None, "version": None, "by": None, "date": None, "why": None}}
    MARKS.mkdir(parents=True, exist_ok=True)
    if resume:                                                            # the record as written first, continued
        first = json.loads(mark(coin_list).read_text())
        if {v: first["by_version"][v]["books"] for v in versions} != {v: per[v]["books"] for v in versions}:
            sys.exit("final test refused: --resume, but a version's strategies or weights changed since the record")
        rec = {**first, "resumed_utc": first.get("resumed_utc", []) + [cb.utc_now()]}
        per = rec["by_version"]
    cb.write_atomic(mark(coin_list), json.dumps(rec, indent=1))           # before any run: the group is used from here
    keys = sorted({k for v in versions for k in per[v]["books"]})
    def finished(k):                     # resumed: a strategy whose chart file was written ran to its end (the chart
        chart = up.record_dir(rows[k], g) / "chart_bars.csv.gz"     # files are made after every coin)
        return sorted(pd.read_csv(chart).coin.unique()) if resume and chart.exists() else None
    ran = {k: (f if (f := finished(k)) is not None else run_book(rows[k], found_all[k][0], python, coin_list)) for k in keys}
    idx = up.PORTFOLIOS / "INDEX.md"
    for v in versions:
        folder = cb.FUNC / "portfolios" / v
        measures = json.loads((folder / "measures.json").read_text())
        weights = per[v]["books"]
        bars = any(ran[k] for k in weights)
        m = up.measure(weights, rows, g, data) if bars else {"this version": None, up.HOLDING: None}
        met = bar_met(m)
        m.pop("ready", None); m.pop("above_0", None)
        out = MARKS / g / v
        an = ap.analyse(v, steps=cb.STEPS, out_dir=out / "analysis", records=g) if bars else None
        one = {"group": g, "coins": rec["coins"], "version": v, "books": weights, "decision": rec["decision"],
               "coins_with_bars": {k: ran[k] for k in weights}, "result": m,
               "workflow_bar": {"rule": BAR, "met": met, "decides": "nothing: information"},
               "report": {"final_coins": portfolio_checks(weights, rows, g, data) if bars else None,
                          "portfolio_coins": portfolio_checks(weights, rows, up.COMMON, data),
                          "analysis": str((out / "analysis").relative_to(cb.STEPS)) if an else None,
                          "text": str((out / "report.md").relative_to(cb.STEPS))}}
        out.mkdir(parents=True, exist_ok=True)
        cb.write_atomic(out / "report.md", report_text(one, an))
        per[v].update({k: one[k] for k in ("coins_with_bars", "result", "workflow_bar", "report")})
        measures["final_test"] = {"record": str(mark(coin_list).relative_to(cb.STEPS)), "says": DECIDES,
                                  "tested_with": [x for x in versions if x != v], "workflow_bar_met": met, **m}
        cb.write_atomic(folder / "measures.json", json.dumps(measures, indent=1))
        vv = m["this version"]
        said = (f"Sharpe {vv['sharpe']} (holding {m[up.HOLDING]['sharpe']}); the workflow's bar "
                f"{'met' if met else 'not met'}; the operator decides" if vv else "no bars on the final coins; the operator decides")
        lines = [l.rsplit("|", 2)[0] + f"| {g}: {said} |" if l.startswith(f"| {v} |") else l for l in idx.read_text().splitlines()]
        cb.write_atomic(idx, "\n".join(lines) + "\n")
    rec.update({"status": "done", "finished_utc": cb.utc_now(), "says": DECIDES,
                "after": "step 13: the final group is redrawn (common/coins.md, a new seed) by the operator or on the "
                         "operator's go; the research does not restart by itself"})
    cb.write_atomic(mark(coin_list), json.dumps(rec, indent=1, default=float))
    return rec


def main():
    a = argparse.ArgumentParser()
    a.add_argument("version", nargs="+", help="one version, or several named before the run (one test of the group)")
    a.add_argument("--python", required=True, help="a venv with trading-bot/requirements.txt (step 4)")
    a.add_argument("--expected", type=Path, help="with several versions: the expected outcomes (a text file), written "
                   "in the group's record before the first run")
    a.add_argument("--resume", action="store_true", help="continue this group's several-version test stopped before any "
                   "result (same versions, same expected outcomes)")
    args = a.parse_args()
    if len(args.version) > 1:
        if not args.expected:
            sys.exit("final test refused: several versions need their expected outcomes (--expected FILE), written before the first run")
        rec = final_test_versions(args.version, args.python, expected=args.expected.read_text(), resume=args.resume)
        for v in args.version:
            b = rec["by_version"][v]
            print(f"final test of {v} on {rec['group']}: {DECIDES} (the workflow's bar "
                  f"{'met' if b['workflow_bar']['met'] else 'not met'}; report {b['report']['text']})")
        return
    args.version = args.version[0]
    rec = final_test(args.version, args.python)
    print(f"final test of {args.version} on {rec['group']}: {DECIDES} (the workflow's bar "
          f"{'met' if rec['workflow_bar']['met'] else 'not met'}; report {rec['report']['text']})")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
