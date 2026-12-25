"""Work 19 `whole`: incomplete common records made again IN FULL, one after the other.   nohup VENV_PYTHON -W ignore whole/remake.py PART COPY [GROUPS, as 1 or 123] [NUMBER at most] [KEY]     BARS=1d SIDE=6 before it: only these bars, so many records side by side     resumable: a key already in whole/<PART>.csv is not made again
Each record: in COPY (another clone of the repository; the shared records are never written) its old result, record, verdict and check are removed, then common_record.py AS IT IS makes it (--register --keys-file, spot prices).
Then: COMPLETE = each coin-window asked by today's rule (common_record.coin_windows) is in the new chart file; reasons counted for the others. SAME DAYS = on the coin-windows both have, day by day: return, position at the previous close, share traded.
Written: a line in whole/<PART>.csv; whole/days/<PART>/<md5>.csv.gz (day, coin, gain after the engine's costs, position at the previous close, share traded); committed and pushed after each record. The bulky files of the copy are then deleted.
SIDE (found by the scales session, whole/make.py on its branch): the engine names a window's folder after the second it ends in; a daily window alone ends in under a second, two share a name and step 4 makes the coin again window by window: same record, several times slower. Side by side it does not happen. No code of the engine changes.
Why this can't leak: the same rule, plans, dates and warm-up as the records; nothing after 2026-08-31 (checked)."""
import csv, hashlib, json, os, shutil, subprocess, sys, threading, time; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
os.environ["PRICE_SERIES"] = "spot"; [os.environ.setdefault(x, "1") for x in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]; LOCK = threading.Lock(); START = threading.Lock(); H = Path(__file__).resolve().parent; S = H.parents[3]; REPO = S.parents[1]
sys.path[:0] = [str(S / p) for p in ("orchestration/common_record/helper", "../../live_preparation/coin_choice/helper", "common")]
import common_record as cr, backtest as bt, coins as cn
W = json.loads(cr.WINDOWS.read_text()); FINAL = {"ICP", "CVX", "QNT", "MANA"}; COINS = cn.common_record_coins(); assert not FINAL & set(COINS) and cn.PRICE_SERIES == "spot"; name = lambda k: hashlib.md5(k.encode()).hexdigest()[:12]
load = lambda p: json.loads(Path(p).read_text()); V = ["ret", "prev_pos", "turn"]
def answers(d): m = {x["measure"]: x["value"] for x in d["step6"].get("measures") or []}; return [d["step5"].get("status"), d["step5"].get("statistic"), d["step6"].get("status"), m.get("sharpe_min"), m.get("sharpe_vs_hold_min"), m.get("calmar_min")]
def git(*a): return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True)
def make(k, part, copy):
    run, rid = k.split("__", 1); C = copy / "strategy_designer_v2/steps_cards"; f, old = cr.folders(run, C), cr.folders(run, S); t0 = time.time(); assert C.resolve() != S.resolve()
    for p in (f["backtests"] / rid, f["verdicts"] / rid, f["checks"] / rid): shutil.rmtree(p, ignore_errors=True)
    (f["result"] / f"{rid}.json").unlink(missing_ok=True); kf = copy.parent / f"whole_{name(k)}.json"; kf.write_text(json.dumps([k])); log = copy.parent / "whole_logs"; log.mkdir(exist_ok=True)
    with open(log / f"{name(k)}.txt", "w") as fh: subprocess.run([sys.executable, str(C / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(kf), "--python", sys.executable], cwd=copy, stdout=fh, stderr=subprocess.STDOUT)
    kf.unlink(); sec = time.time() - t0; new = load(f["result"] / f"{rid}.json"); was = load(old["result"] / f"{rid}.json"); plan = cr.find_plan(run, rid)[0]; bar = cr.header_fields(plan.read_text())["data-bar"]
    per = cr.coin_windows(W, COINS, cr.coins.usable, cr.coins.plan_warmup(sys.executable, plan.with_name(plan.stem + "_config.json"), bar), None, bar); ask = {(c, i) for c in COINS for i in per[c][0]}; why = {}
    for c in COINS:
        for r, l in per[c][1].items(): q = str(r).split(":")[0]; why[q] = why.get(q, 0) + len(l)
    b = pd.read_csv(f["backtests"] / rid / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp"]); assert str(b.timestamp.max())[:10] <= "2026-08-31"; b = b[["coin", "window"]].drop_duplicates(); have = {(c[:-3], int(w[1:])) for c, w in zip(b.coin, b.window)}
    N, O = bt.book_days(f["backtests"] / rid, COINS), bt.book_days(old["backtests"] / rid, COINS); m = O.merge(N, on=["coin", "window", "day"], how="left", suffixes=("_o", "_n")); both = m.ret_n.notna(); gap = {v: (m[v + "_o"].fillna(0) - m[v + "_n"].fillna(0)).abs()[both] for v in V}; off = pd.concat(gap, axis=1).max(axis=1) > 1e-9; lost = m[~both]; first = m[both][off]
    out = H / "days" / part; out.mkdir(parents=True, exist_ok=True); x = N.copy(); x["coin"] = x.coin.str.removesuffix("USD"); x["day"] = x.day.dt.strftime("%Y-%m-%d"); x[["ret", "turn", "prev_pos"]] = x[["ret", "turn", "prev_pos"]].round(7); x[["day", "coin", *V]].to_csv(out / f"{name(k)}.csv.gz", index=False, float_format="%.7g", compression={"method": "gzip", "mtime": 0})
    a, z = answers(was), answers(new); row = {"key": k, "name": name(k), "bar": bar, "asked": len(ask), "present": len(ask & have), "complete": ask <= have, "not asked, reasons": "; ".join(f"{q} {n}" for q, n in why.items()), "present then": sum(was["coin_windows"].values()), "step5 then": a[0], "step5 now": z[0], "t then": a[1], "t now": z[1], "step6 then": a[2], "step6 now": z[2], "sharpe then": a[3], "sharpe now": z[3], "less holding then": a[4], "less holding now": z[4], "calmar then": a[5], "calmar now": z[5],
        "old coin-days": len(O), "old coin-days gone": len(lost), "old coin-days that differ": int(off.sum()), "largest gap, return": float(gap["ret"].max()), "largest gap, position": float(gap["prev_pos"].max()), "largest gap, traded": float(gap["turn"].max()), "differ in": " ".join(sorted({f"{c[:-3]}/{w}" for c, w in zip(first.coin, first.window)}, key=str)[:12]), "seconds": round(sec)}
    for q in ("t then", "t now", "sharpe then", "sharpe now", "less holding then", "less holding now", "calmar then", "calmar now"): row[q] = None if row[q] is None else round(row[q], 4)
    p = H / f"{part}.csv"
    with LOCK, open(p, "a", newline="") as fh:
        there = p.stat().st_size > 0
        w = csv.DictWriter(fh, list(row)); there or w.writeheader(); w.writerow(row)
    shutil.rmtree(f["backtests"] / rid); return row
if __name__ == "__main__":
    part, copy = sys.argv[1], Path(sys.argv[2]).resolve(); G = sys.argv[3] if len(sys.argv) > 3 else "123"; most = int(sys.argv[4]) if len(sys.argv) > 4 else 999; J = pd.read_csv(H / "jobs.csv"); J = J[(J.part == part) & J.group.astype(str).isin(list(G))]; J = J[J.key == sys.argv[5]] if len(sys.argv) > 5 else J; p = H / f"{part}.csv"; done = set(pd.read_csv(p).key) if p.exists() else set()
    if "BARS" in os.environ: J = J[J.bar.isin(os.environ["BARS"].split(","))]
    def go(k):
        with START: time.sleep(25 if int(os.environ.get("SIDE", 1)) > 1 else 0)      # one start at a time: each reads the whole git index first (630 MB)
        try: r = make(k, part, copy)
        except BaseException as e: print("FAILED", k, type(e).__name__, str(e)[:300], flush=True); return
        print(r["name"], r["bar"], k[-50:], "| complete", r["complete"], r["present"], "/", r["asked"], "| old days", r["old coin-days"], "gone", r["old coin-days gone"], "differ", r["old coin-days that differ"], "|", r["step5 then"], "->", r["step5 now"], "|", r["step6 then"], "->", r["step6 now"], "|", r["seconds"], "s", flush=True)
        with LOCK:
            rel = str(H.relative_to(REPO)); st = git("status", "--porcelain", "--", *(f"strategy_designer_v2/steps_cards/{x}" for x in ("05_verification", "06_profitability", "orchestration/common_record"))).stdout; assert not st, st[:300]
            git("add", rel); git("commit", "-q", "-m", f"Work 19, part {part}: {k[:60]} made again in full\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_012maTgXwogxDCpgUbaZrKJc", "--", rel); q = git("push", "-q", "origin", "HEAD:study-1m-patterns-20261223"); q.returncode and print("push:", q.stderr[-300:], flush=True)
    with ThreadPoolExecutor(int(os.environ.get("SIDE", 1))) as ex: list(ex.map(go, [k for k in J.key if k not in done][:most]))
    print("end", flush=True)
