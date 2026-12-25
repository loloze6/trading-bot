"""Work 19: one part's incomplete common records made again in full, in a copy of the repository.   VENV_PYTHON -W ignore whole/make.py PART HOURS SIDE [KEYS]   -> whole/PART.csv, whole/days/PART/*.csv.gz
The copy: ~/whole/lean, a worktree of c9cf5cd059c without the 1.8 million files of 04_backtest's records (the engine asks `git status` in every process: 10 s and 630 MB each in a full copy, 0.5 s here):
  git worktree add --no-checkout --detach ~/whole/lean c9cf5cd059c; there: git sparse-checkout set --cone --sparse-index trading-bot live_preparation strategy-research and, in steps_cards, common 03_test_plan 04_backtest/helper 04_backtest/windows 05_verification 06_profitability orchestration; git checkout
Each record: its old files are read from the working clone (never written there), common_record.py makes it again as it is (spot prices), then: complete (each coin-window asked by the engine's own rule is there), the old coin-windows give the same bars, answers then and now.
HOURS: no record is started that would not end within them. KEYS: a text file, one key a line: these records only, whatever their part; PART then only names the files written. SIDE: how many daily records are made side by side (hourly and 4-hour ones: 2). Why: the engine names a window's folder after the second it ends in; alone on this machine a daily window ends in under a second, two share a folder, and step 4 then makes the coin again one window at a time (same record, 6 times slower).
No code changed, only how many run at once. A record already in PART.csv is not made again. Why this can't leak: the records' own rule, dates and warm-up; nothing decided."""
import csv, gzip, json, os, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
os.environ.pop("PRICE_SERIES", None); [os.environ.setdefault(k, "1") for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; HOME = Path.home() / "whole"; REPO = HOME / "lean"; S = REPO / "strategy_designer_v2/steps_cards"; MINE = H.parents[5]; OLD = H.parents[3]; assert not str(H).startswith(str(REPO))
sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "common")] + [str(REPO / "live_preparation/coin_choice/helper")]
import common_record as cr, backtest as bt; W = json.loads(cr.WINDOWS.read_text()); COINS = cr.coins.common_record_coins()
LOCK = threading.Lock()
def places(run, i, s=S): f = cr.folders(run, s); return {"record": f["backtests"] / i, "verdict": f["verdicts"] / i, "check": f["checks"] / i, "result": f["result"] / f"{i}.json"}
def bars(p): return pd.read_csv(p / "chart_bars.csv.gz").set_index(["coin", "window", "timestamp"])
def answers(p):
    r = json.loads(p.read_text()); m = {x["measure"]: x["value"] for x in r["step6"]["measures"]}; return [r["step5"]["status"], r["step5"]["statistic"], r["step6"]["status"], m.get("sharpe_min"), m.get("sharpe_vs_hold_min"), m.get("calmar_min")]
def make(part, j):
    key = j["key"]; run, i = key.split("__", 1); P = places(run, i); old = HOME / "old" / key; t = time.time()
    if not old.exists():      # the old files, copied once
        tmp = HOME / "old" / (key + ".part"); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True); [shutil.copytree(p, tmp / n) if p.is_dir() else shutil.copy(p, tmp / f"{n}.json") for n, p in places(run, i, OLD).items()]; tmp.rename(old)
    c = Path("04_backtest") / run / "backtests" / i / "config.json"      # what find_plan looks for when the plan is in another run
    if (OLD / c).exists() and not (S / c).exists(): (S / c).parent.mkdir(parents=True, exist_ok=True); shutil.copy(OLD / c, S / c)
    [shutil.rmtree(p, ignore_errors=True) if n != "result" else p.unlink(missing_ok=True) for n, p in P.items()]
    kf = HOME / f"key_{abs(hash(key))}.json"; kf.write_text(json.dumps([key])); log = HOME / "logs"; log.mkdir(exist_ok=True)
    with open(log / f"{key[:200]}.log", "w") as g: e = subprocess.run([sys.executable, "-W", "ignore", str(S / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(kf), "--python", sys.executable], stdout=g, stderr=subprocess.STDOUT, cwd=S).returncode
    assert e == 0 and P["result"].exists(), f"{key}: common_record.py failed, see its log"; sec = time.time() - t
    N, O = bars(P["record"]), bars(old / "record"); plan = cr.find_plan(run, i, S)[0]; bar = cr.header_fields(plan.read_text())["data-bar"]; z = cr.coin_windows(W, COINS, cr.coins.usable, cr.coins.plan_warmup(sys.executable, plan.with_name(plan.stem + "_config.json"), bar), None, bar)
    cw = lambda X: {(c[:-3], int(w[1:])) for c, w in X.index.droplevel(2).unique()}; ask, have, had = {(c, k) for c in COINS for k in z[c][0]}, cw(N), cw(O); why = {}
    for c in COINS:
        for r, ks in z[c][1].items(): r = r.split(":")[0].replace(",", ""); r = "a hole in its prices" if "hole" in r else r; why[r] = why.get(r, 0) + len(ks)
    both = have & had; pick = lambda X: X[[(c[:-3], int(w[1:])) in both for c, w in zip(X.index.get_level_values(0), X.index.get_level_values(1))]]; a, b = pick(N), pick(O); x = a.join(b, rsuffix="_o", how="inner"); gap = {}
    for c in ("close", "position", "value", "forecast"): u, v = x[c].to_numpy(float), x[c + "_o"].to_numpy(float); d = np.where(np.isnan(u) & np.isnan(v), 0, np.abs(u - v) / (np.maximum(np.abs(v), 1e-12) if c in ("close", "value") else 1)); gap[c] = float(np.nanmax(np.where(np.isnan(d), np.inf, d))); gap["n " + c] = int((d > 1e-9).sum()); x["bad " + c] = d > 1e-9
    off = x[x[[c for c in x if str(c).startswith("bad")]].any(axis=1)]; same = len(off) == 0 and len(a) == len(b) == len(x)
    if len(off): off.reset_index().to_csv(HOME / f"off_{key[:200]}.csv.gz", index=False)
    d = bt.book_days(P["record"], COINS)[["day", "coin", "ret", "prev_pos", "turn"]]; f = H / "days" / part / f"{key[:200]}.csv.gz"; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(gzip.compress(d.to_csv(index=False, float_format="%.6g").encode(), mtime=0))
    then, now = answers(old / "result.json"), answers(P["result"]); q = lambda v: v if isinstance(v, str) or v is None else round(float(v), 4)
    row = {"key": key, "group": j["group"], "bar": bar, "asked": len(ask), "present": len(ask & have), "present before": len(ask & had), "not asked but present": len(have - ask), "complete": ask <= have, "reasons": json.dumps(why).replace('"', ""), **{f"{n} {w}": q(v) for w, L in (("then", then), ("now", now)) for n, v in zip(("step5", "t", "step6", "sharpe", "minus holding", "calmar"), L)},
           "same days": same, "bars compared": len(x), "bars only new or only old": f"{len(a) - len(x)} {len(b) - len(x)}", "bars that differ": len(off), "windows that differ": len(off.reset_index()[["coin", "window"]].drop_duplicates()) if len(off) else 0, **{f"gap {c}": f"{gap[c]:.3g}" for c in ("close", "position", "value", "forecast")}, "seconds": round(sec)}
    for w in P["record"].iterdir():      # bulky files, made here, not needed any more
        if w.is_dir(): shutil.rmtree(w)
    F = H / f"{part}.csv"
    with LOCK, F.open("a", newline="") as g: w = csv.DictWriter(g, list(row)); g.tell() or w.writeheader(); w.writerow(row)
    print(f"{key[-70:]} | complete {row['complete']} {row['present']}/{row['asked']} | same days {same}, {len(x)} bars, differ {len(off)} | {sec:.0f} s", flush=True)
    with LOCK: commit(part, key)
def commit(part, key):
    g = lambda *a: subprocess.run(["git", "-C", str(MINE), *a], capture_output=True, text=True); o = [l for l in g("status", "--porcelain").stdout.splitlines() if "/fast/whole/" not in l]; assert not o, f"changed outside whole/: {o[:3]}"
    g("add", str(H / f"{part}.csv"), str(H / "days" / part)); c = g("commit", "-m", f"Work 19, part {part}: {key[-60:]} made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_012maTgXBHH6hYFbzp95STTH"); p = g("push", "origin", "HEAD"); print("  committed", c.returncode == 0, "pushed", p.returncode == 0, flush=True)
if __name__ == "__main__":
    part, hours, side = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); t0 = time.time(); keys = set(Path(sys.argv[4]).read_text().split()) if len(sys.argv) > 4 else None; F = H / f"{part}.csv"; done = {r["key"] for r in csv.DictReader(F.open())} if F.exists() else set(); J = [j for j in csv.DictReader((H / "jobs.csv").open()) if (j["key"] in keys if keys else j["part"] == part) and j["key"] not in done]
    def go(j, n):
        if (time.time() - t0) / 3600 + 1.25 * float(j["hours"]) * n / 2 > hours: print("no time left for", j["key"][-60:], j["hours"], flush=True); return
        try: make(part, j)
        except BaseException as e: print("FAILED", j["key"][-60:], type(e).__name__, str(e)[:300], flush=True)
    for g in "123":      # group by group, the daily ones first inside a group
        for daily, n in ((True, side), (False, 2)):
            with ThreadPoolExecutor(n) as ex: list(ex.map(lambda j: go(j, n), [j for j in J if j["group"] == g and (j["bar"] == "1d") == daily][::-1 if daily else 1]))
    print("END", round((time.time() - t0) / 60), "min", flush=True)
