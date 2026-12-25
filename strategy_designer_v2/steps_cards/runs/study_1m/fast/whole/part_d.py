"""Work 19 `whole`, PART D: 56 common records made again IN FULL (BRIEFS.md, Work 19; finding 76, topic 84).   VENV_PYTHON -W ignore whole/part_d.py setup | run [SIDE] [FIRST] | read      -> whole/D.csv (a line a record), whole/days/D/<n>.csv.gz
HOW: orchestration/common_record/helper/common_record.py, unchanged, `--register --keys-file` with one key at a time, in a COPY of commit c9cf5cd059c (/root/whole_copy, a clone apart, 04_backtest's old runs not taken out, the old result files of my keys removed there), PRICE_SERIES=spot. The working clone's shared folders are only read.
A RECORD COUNTS if complete: every coin-window common_record.coin_windows asks today is in chart_bars.csv.gz; the windows left out are counted by the engine's own reasons. PROOF ONE: on the coin-windows the old record had, bar by bar, the same position and the same value (largest gap said; a window differs if a value differs by more than 0.01 %, or a position, or a bar is in one only).
RESUMES: a key already in D.csv is not run again; committed after each record by the caller. Bulky per-window files are deleted in the copy once the line and the copy of the days are written.
EXPECTED, written before any new answer is opened (known then: finding 76, v28's honest figure fell once whole; the hourly windows missing are mostly 2025-26, weaker years, and 9 coins never run at all):
 Group 1 (4 hourly, 13 daily; step 5 confirmed 17 of 17; step 6 profitable 5 of 17). Step 5: 1 turns to not confirmed, an hourly one; the daily t move by under 0.3, except the two that lacked 89 windows. Step 6: 1 of the 5 profitable falls; 1 of the 12 others rises (a daily one with 89 windows missing); the hourly stay not profitable.
 Group 2 (2 hourly, 2 of 4 hours, 16 daily; all confirmed and profitable). Step 5: 1 falls. Step 6: 4 fall: both hourly, one of 4 hours, one daily.
 Group 3 (1 of 4 hours, 18 daily). Step 5: 2 inconclusive become confirmed (more windows, a larger t), 1 confirmed falls. Step 6: 2 fall, 1 rises.
 In all 13 answers of 112, more down than up. Proof one: the same days everywhere; if not, first guess prices corrected since, then the code.
WHY THIS CAN'T LEAK: the same plans, windows and warm-up rule as the records themselves; no window ends after 2026-08-31; nothing is chosen."""
import csv, json, os, shutil, subprocess, sys, threading, time; from collections import Counter; from pathlib import Path
os.environ["PRICE_SERIES"] = "spot"; HERE = Path(__file__).resolve().parent; MINE = HERE.parents[3]; COPY = Path(os.environ.get("WHOLE_COPY", "/root/whole_copy2"))      # copy2: sparse, light index: the engine's git status at each window takes 0.6 s in place of 3.6 (the scales session's finding)
S = COPY / "strategy_designer_v2/steps_cards"; PY = "/root/venv/bin/python"; OUT = HERE / "D.csv"; DAYS = HERE / "days/D"
sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "common", "../../live_preparation/coin_choice/helper")]
JOBS = [dict(r, n=i) for i, r in enumerate(q for q in csv.DictReader(open(HERE / "jobs.csv")) if q["part"] == "D")]; F = "n,key,group,bar,asked,present,left out,step5 then,t then,step5 now,t now,step6 then,sharpe then,step6 now,sharpe now,coin-windows in both,that differ,largest gap in value %,positions that differ,bars in one only,seconds,made".split(",")
LOCK = threading.Lock(); [os.environ.setdefault(k, "1") for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]
def cr(): import common_record as c; return c
def setup():
    c = cr(); B = {b["key"]: b for b in json.loads(c.REGISTER.read_text())}
    for j in JOBS:
        b = B[j["key"]]; run, i = b["run"], b["id"]; o = S / "orchestration/common_record" / run / f"{i}.json"; o.unlink(missing_ok=True); [shutil.rmtree(S / d / run / "common" / e / i, ignore_errors=True) for d, e in (("05_verification", "verdicts"), ("06_profitability", "checks"), ("04_backtest", "backtests"))]
        g = MINE / "04_backtest" / run / "backtests" / i / "config.json"      # find_plan compares it for a book whose plan sits in another run
        if g.exists(): t = S / "04_backtest" / run / "backtests" / i; t.mkdir(parents=True, exist_ok=True); shutil.copy(g, t)
        c.find_plan(run, i)
    print("56 plans found, old results removed in the copy")
def bars(p):       # only the 25 coins of the common records, by name: the 4 final coins are never read
    import pandas as pd; x = pd.read_csv(p / "chart_bars.csv.gz"); return x[x.coin.isin([f"{q}USD" for q in cr().coins.common_record_coins()])].set_index(["coin", "window", "timestamp"]).sort_index()
def one(j):
    import numpy as np, pandas as pd; c = cr(); b = next(x for x in json.loads(c.REGISTER.read_text()) if x["key"] == j["key"]); run, i = b["run"], b["id"]; k = Path(f"/tmp/whole_{os.getpid()}_{j['n']}.json"); k.write_text(json.dumps([j["key"]])); t0 = time.time()
    r = subprocess.run([PY, str(S / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(k), "--python", PY], cwd=COPY, capture_output=True, text=True); k.unlink(); (Path("/root/whole_logs")).mkdir(exist_ok=True); (Path("/root/whole_logs") / f"{j['n']}.log").write_text(r.stdout + r.stderr); sec = round(time.time() - t0)
    new = json.loads((S / "orchestration/common_record" / run / f"{i}.json").read_text()); old = json.loads((MINE / "orchestration/common_record" / run / f"{i}.json").read_text()); rec = S / "04_backtest" / run / "common/backtests" / i; orec = MINE / "04_backtest" / run / "common/backtests" / i
    plan = c.find_plan(run, i)[0]; bar = c.header_fields(plan.read_text())["data-bar"]; W = json.loads(c.WINDOWS.read_text()); per = c.coin_windows(W, c.coins.common_record_coins(), c.coins.usable, c.coins.plan_warmup(PY, plan.with_name(i + "_config.json"), bar), None, bar)
    N, O = bars(rec), bars(orec); key = lambda x: set(zip(*[x.index.get_level_values(q) for q in ("coin", "window")])); have, was = key(N), key(O); ask = {(q + "USD", f"w{w}") for q, (keep, _) in per.items() for w in keep}; assert ask <= have, f"{j['key']}: {len(ask - have)} coin-windows asked are not there: {sorted(ask - have)[:5]}"
    left = Counter(str(why).split(":")[0] for _, l in per.values() for why, ws in l.items() for _ in ws); both = have & was; sel = lambda x: x[[q in both for q in zip(x.index.get_level_values("coin"), x.index.get_level_values("window"))]]; m = sel(N)[["position", "value"]].join(sel(O)[["position", "value"]], how="outer", lsuffix="", rsuffix="_o"); lone = m.isna().any(axis=1); gap = (m.value / m.value_o - 1).abs() * 100; pd_ = (m.position - m.position_o).abs() > 1e-6; bad = lone | (gap > .01) | pd_
    sh = lambda d: next((x["value"] for x in d["step6"].get("measures") or [] if x["measure"] == "sharpe_min"), None); line = dict(zip(F, [j["n"], j["key"], j["group"], bar, len(ask), len(ask & have), "; ".join(f"{a} {n}" for a, n in left.items()), old["step5"].get("status"), old["step5"].get("statistic"), new["step5"].get("status"), new["step5"].get("statistic"), old["step6"].get("status"), sh(old), new["step6"].get("status"), sh(new), len(both), len({q[:2] for q in m.index[bad]}), round(float(gap.max()), 4), int(pd_[~lone].sum()), int(lone.sum()), sec, new["made_utc"]]))
    import backtest as bt; d = bt.book_days(rec, c.coins.common_record_coins()); DAYS.mkdir(parents=True, exist_ok=True); d[["day", "coin", "ret", "prev_pos", "turn"]].to_csv(DAYS / f"{j['n']:02d}.csv.gz", index=False, float_format="%.6g", compression={"method": "gzip", "mtime": 0})
    with LOCK, OUT.open("a", newline="") as f: w = csv.DictWriter(f, F); f.tell() or w.writeheader(); w.writerow(line)
    for x in list(rec.iterdir()):
        if x.name not in ("run.md", "chart_bars.csv.gz", "chart_trades.csv.gz", "config.json"): shutil.rmtree(x) if x.is_dir() else x.unlink()
    print({a: line[a] for a in ("n", "bar", "asked", "present", "coin-windows in both", "that differ", "largest gap in value %", "positions that differ", "bars in one only", "seconds")}, "days copy", round((DAYS / f"{j['n']:02d}.csv.gz").stat().st_size / 1e6, 2), "MB", flush=True)
def save(j): g = lambda *a: subprocess.run(["git", "-C", str(HERE), *a], capture_output=True, text=True); g("add", "D.csv", "days/D"); g("commit", "-qm", f"whole D: record {j['n']} of 56 made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_012maTgUivTTZEsnnDDSvRT9"); p = g("push", "-q", "origin", "study-1m-premium-20261223"); p.returncode and print("push:", p.stderr[-300:], flush=True)
def run(side="1", first="0"):
    """my records in their order, SIDE at once: a daily window ends in under a second and two would share the engine's folder when alone on the machine, and be made again one by one (found by the scales session: whole/make.py); same record, faster side by side"""
    from concurrent.futures import ThreadPoolExecutor
    done = {r["n"] for r in csv.DictReader(OUT.open())} if OUT.exists() else set(); todo = [j for j in JOBS if int(first) <= j["n"] <= 16 and str(j["n"]) not in done]      # lines 17 to 22 went to checker C, 23 to 36 to the limits session, group 3 to the twins session (the study session, 2026-12-25)
    cr(); import pandas, backtest
    def go(j):
        try: one(j)
        except BaseException as e: print("FAILED", j["n"], repr(e)[:400], flush=True); return
        with LOCK: save(j)
    with ThreadPoolExecutor(int(side)) as ex: list(ex.map(go, todo))
def read():
    import pandas as pd; d = pd.read_csv(OUT)
    for g, x in [*d.groupby("group"), ("all", d)]: print("group", g, len(x), "| step 5 turns", {f"{a} -> {b}": int(n) for (a, b), n in x[x["step5 then"] != x["step5 now"]].groupby(["step5 then", "step5 now"]).size().items()}, "| step 6 turns", {f"{a} -> {b}": int(n) for (a, b), n in x[x["step6 then"] != x["step6 now"]].groupby(["step6 then", "step6 now"]).size().items()}, "| records whose old days differ", int((x["that differ"] > 0).sum()), "| hours", round(x.seconds.sum() / 3600, 1))
    print(d[["n", "bar", "asked", "that differ", "step5 now", "t then", "t now", "step6 then", "step6 now", "sharpe then", "sharpe now"]].round(2).to_string())
if __name__ == "__main__": {"setup": setup, "run": run, "read": read}[sys.argv[1]](*sys.argv[2:])
