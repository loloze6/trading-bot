"""Work 19 `whole`, PART D, GROUP 3: 19 common records made again IN FULL (BRIEFS.md, Work 19; finding 76, topic 84).   VENV_PYTHON -W ignore whole/part_d3.py setup | run [n] | read      -> whole/D3.csv (a line a record), whole/days/D3/<n>.csv.gz
The way of the premium session's whole/part_d.py (branch study-1m-premium-20261223, 25 December), its code kept but for the group, the file names, the branch; n = its numbers in part D (37 to 55), so the two files can be put end to end.
HOW: orchestration/common_record/helper/common_record.py, unchanged, `--register --keys-file` with one key at a time, in a COPY of commit f774ddfe4d4 (/root/whole_copy, a clone apart, 04_backtest's old runs not taken out, the old results of my keys removed there), PRICE_SERIES=spot. Code, prices and cards are the same as at part_d's
commit c9cf5cd059c (git diff of trading-bot, live_preparation, common, orchestration, steps 0*: empty). The working clone's shared folders are only read.
A RECORD COUNTS if complete: every coin-window common_record.coin_windows asks today is in chart_bars.csv.gz; the windows left out are counted by the engine's own reasons. PROOF ONE: on the coin-windows the old record had, bar by bar, the same position and the same value (largest gap said; a window differs if a value differs by more
than 0.01 %, or a position, or a bar is in one only).
FASTER from record 43 on (the study session's advice, scales session's whole/make.py): a light copy (/root/whole_lean, same files, but its own commit, never pushed, holds none of 04_backtest's old runs: a sparse checkout alone opened to 2 GB a process as soon as a record was written there) because each engine process asks `git status`; so a new record's `commit` names that copy; four records side by side. How many run at once changes, no code of a record.
RESUMES: a key already in D3.csv is not run again; a commit after each record. Bulky per-window files are deleted in the copy once the line and the copy of the days are written.
WHAT IS READ: the 25 coins of coins.common_record_coins(), by name; the four final coins' records and prices are not opened by this file.
EXPECTED, written before any new answer of group 3 is opened (seen before: jobs.csv's old answers; part_d's own expectation; its record 16, of group 1, unchanged):
 Step 5 (4 confirmed, 15 inconclusive): 1 confirmed falls (n 49, t 2.7, the weakest); 1 inconclusive becomes confirmed (one of those that lacked 89 windows).
 Step 6 (6 profitable, 13 not): 2 of the 6 fall (n 37, of 4 hours, 186 windows missing; one of the dailies that lacked 86 to 89); 1 of the 13 rises.
 The records that lacked 4 to 11 windows: t moves by less than 0.3, no step 6 answer turns. In all 5 answers of 38. Proof one: the same days everywhere.
WHY THIS CAN'T LEAK: the same plans, windows and warm-up rule as the records themselves; no window ends after 2026-08-31; nothing is chosen."""
import csv, json, os, shutil, subprocess, sys, time; from collections import Counter; from pathlib import Path
os.environ["PRICE_SERIES"] = "spot"; HERE = Path(__file__).resolve().parent; MINE = HERE.parents[3]; COPY = Path("/root/whole_lean"); S = COPY / "strategy_designer_v2/steps_cards"; PY = "/root/venv/bin/python"; OUT = HERE / "D3.csv"; DAYS = HERE / "days/D3"
sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "common", "../../live_preparation/coin_choice/helper")]
JOBS = [dict(r, n=i) for i, r in enumerate(q for q in csv.DictReader(open(HERE / "jobs.csv")) if q["part"] == "D") if r["group"] == "3"]; F = "n,key,group,bar,asked,present,left out,step5 then,t then,step5 now,t now,step6 then,sharpe then,step6 now,sharpe now,coin-windows in both,that differ,largest gap in value %,positions that differ,bars in one only,seconds,made".split(",")
def cr(): import common_record as c; return c
def setup():
    c = cr(); B = {b["key"]: b for b in json.loads(c.REGISTER.read_text())}
    for j in left():
        b = B[j["key"]]; run, i = b["run"], b["id"]; o = S / "orchestration/common_record" / run / f"{i}.json"; o.unlink(missing_ok=True); [shutil.rmtree(S / d / run / "common" / e / i, ignore_errors=True) for d, e in (("05_verification", "verdicts"), ("06_profitability", "checks"), ("04_backtest", "backtests"))]
        g = MINE / "04_backtest" / run / "backtests" / i / "config.json"      # find_plan compares it for a book whose plan sits in another run
        if g.exists(): t = S / "04_backtest" / run / "backtests" / i; t.mkdir(parents=True, exist_ok=True); shutil.copy(g, t)
        c.find_plan(run, i)
    print(f"{len(left())} plans found, old results removed in the copy")
def bars(p):       # only the 25 coins of the common records, by name: the 4 final coins are never read
    import pandas as pd; x = pd.read_csv(p / "chart_bars.csv.gz"); return x[x.coin.isin([f"{q}USD" for q in cr().coins.common_record_coins()])].set_index(["coin", "window", "timestamp"]).sort_index()
def one(j):
    import numpy as np, pandas as pd; c = cr(); b = next(x for x in json.loads(c.REGISTER.read_text()) if x["key"] == j["key"]); run, i = b["run"], b["id"]; k = Path(f"/tmp/whole_d3_{j['n']}.json"); k.write_text(json.dumps([j["key"]])); t0 = time.time()
    r = subprocess.run([PY, str(S / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(k), "--python", PY], cwd=COPY, capture_output=True, text=True); k.unlink(); (Path("/root/whole_logs")).mkdir(exist_ok=True); (Path("/root/whole_logs") / f"{j['n']}.log").write_text(r.stdout + r.stderr); sec = round(time.time() - t0)
    new = json.loads((S / "orchestration/common_record" / run / f"{i}.json").read_text()); old = json.loads((MINE / "orchestration/common_record" / run / f"{i}.json").read_text()); rec = S / "04_backtest" / run / "common/backtests" / i; orec = MINE / "04_backtest" / run / "common/backtests" / i
    plan = c.find_plan(run, i)[0]; bar = c.header_fields(plan.read_text())["data-bar"]; W = json.loads(c.WINDOWS.read_text()); per = c.coin_windows(W, c.coins.common_record_coins(), c.coins.usable, c.coins.plan_warmup(PY, plan.with_name(i + "_config.json"), bar), None, bar)
    N, O = bars(rec), bars(orec); key = lambda x: set(zip(*[x.index.get_level_values(q) for q in ("coin", "window")])); have, was = key(N), key(O); ask = {(q + "USD", f"w{w}") for q, (keep, _) in per.items() for w in keep}; assert ask <= have, f"{j['key']}: {len(ask - have)} coin-windows asked are not there: {sorted(ask - have)[:5]}"
    left = Counter(str(why).split(":")[0] for _, l in per.values() for why, ws in l.items() for _ in ws); both = have & was; sel = lambda x: x[[q in both for q in zip(x.index.get_level_values("coin"), x.index.get_level_values("window"))]]; m = sel(N)[["position", "value"]].join(sel(O)[["position", "value"]], how="outer", lsuffix="", rsuffix="_o"); lone = m.isna().any(axis=1); gap = (m.value / m.value_o - 1).abs() * 100; pd_ = (m.position - m.position_o).abs() > 1e-6; bad = lone | (gap > .01) | pd_
    sh = lambda d: next((x["value"] for x in d["step6"].get("measures") or [] if x["measure"] == "sharpe_min"), None); line = dict(zip(F, [j["n"], j["key"], j["group"], bar, len(ask), len(ask & have), "; ".join(f"{a} {n}" for a, n in left.items()), old["step5"].get("status"), old["step5"].get("statistic"), new["step5"].get("status"), new["step5"].get("statistic"), old["step6"].get("status"), sh(old), new["step6"].get("status"), sh(new), len(both), len({q[:2] for q in m.index[bad]}), round(float(gap.max()), 4), int(pd_[~lone].sum()), int(lone.sum()), sec, new["made_utc"]]))
    import backtest as bt; d = bt.book_days(rec, c.coins.common_record_coins()); DAYS.mkdir(parents=True, exist_ok=True); d[["day", "coin", "ret", "prev_pos", "turn"]].to_csv(DAYS / f"{j['n']:02d}.csv.gz", index=False, float_format="%.6g", compression={"method": "gzip", "mtime": 0})
    new_file = not OUT.exists()
    with OUT.open("a", newline="") as f: w = csv.DictWriter(f, F); new_file and w.writeheader(); w.writerow(line)
    for x in list(rec.iterdir()):
        if x.name not in ("run.md", "chart_bars.csv.gz", "chart_trades.csv.gz", "config.json"): shutil.rmtree(x) if x.is_dir() else x.unlink()
    print({a: line[a] for a in ("n", "bar", "asked", "present", "coin-windows in both", "that differ", "largest gap in value %", "positions that differ", "bars in one only", "seconds")}, "days copy", round((DAYS / f"{j['n']:02d}.csv.gz").stat().st_size / 1e6, 2), "MB", flush=True)
def commit(n):
    g = lambda *a: subprocess.run(["git", "-C", str(HERE), *a], capture_output=True, text=True); g("add", "D3.csv", "days/D3"); g("commit", "-qm", f"whole D3: record {n} (part D, group 3, 19 records) made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_012maTgXfygdtF4AZuM1BzeQ"); p = g("push", "-q", "origin", "study-1m-twins-20261224"); p.returncode and print("push:", p.stderr[-300:], flush=True)
def left(): done = {r["n"] for r in csv.DictReader(OUT.open())} if OUT.exists() else set(); return [j for j in JOBS if str(j["n"]) not in done]
def run(side="4"):      # each record in its own process; commits one at a time, here
    from concurrent.futures import ProcessPoolExecutor, as_completed
    with ProcessPoolExecutor(int(side)) as ex:
        F_ = {ex.submit(one, j): j["n"] for j in left()}
        for f in as_completed(F_): e = f.exception(); print("FAILED", F_[f], repr(e)[:300], flush=True) if e else commit(F_[f])
def read():
    import pandas as pd; d = pd.read_csv(OUT)
    for g, x in [*d.groupby("group"), ("all", d)]: print("group", g, len(x), "| step 5 turns", {f"{a} -> {b}": int(n) for (a, b), n in x[x["step5 then"] != x["step5 now"]].groupby(["step5 then", "step5 now"]).size().items()}, "| step 6 turns", {f"{a} -> {b}": int(n) for (a, b), n in x[x["step6 then"] != x["step6 now"]].groupby(["step6 then", "step6 now"]).size().items()}, "| records whose old days differ", int((x["that differ"] > 0).sum()), "| hours", round(x.seconds.sum() / 3600, 1))
    print(d[["n", "bar", "asked", "that differ", "step5 now", "t then", "t now", "step6 then", "step6 now", "sharpe then", "sharpe now"]].round(2).to_string())
if __name__ == "__main__": {"setup": setup, "run": run, "read": read}[sys.argv[1]](*sys.argv[2:])
