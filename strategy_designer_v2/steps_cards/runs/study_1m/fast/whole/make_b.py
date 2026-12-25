"""Work 19, part B: 50 incomplete common records made again in full.   VENV_PYTHON -W ignore whole/make_b.py GROUP|KEY... [--push]   -> whole/B.csv (a line a record), whole/days/B/<key>.csv.gz
The making is common_record.py's own, unchanged, called in a COPY of the repository (commit c9cf5cd059c; since the 5th record a light one, /root/whole/lean, only the folders the engine needs, as whole/make.py of part C says: the engine asks `git status` in every process, 4 s before, 0.5 s now), spot prices, today's warm-up; the key's old results are removed IN THE COPY only. This file only calls it, checks and sums up. The old record is read in this clone and never written: its own folder, by name, and the 25 coins of common_record_coins() only, never the final ones.
COMPLETE: pull/complete.py's rule: 25 coins x 32 windows, each one has rows in chart_bars.csv.gz or a reason the engine's rule gives today (common_record.coin_windows, recomputed here). Else "complete" is no, and the hole is listed.
SAME DAYS: on the coin-windows in both records, day by day (live_backtest.book_days): the gain after the engine's costs and the position at the previous close. A day is the same if both differ by under 1e-5 (the files keep 6 digits). Written: windows in both, windows with a day that differs, largest gap of gain and of position; and closes that differ (a price corrected since).
DAYS: day, coin, ret (gain after the engine's costs), prev_pos (position at the previous close), traded (share traded, summed over the day's bars).
SIDE BY SIDE (from the scales session, 2026-12-25): the engine names a window's folder after the second it ends in; alone, daily windows end in under a second, two share a folder and step 4 makes the coin again one window at a time (same record, slower). So 4 daily records are made at once (proven by the scales session with a light copy; 6 in a full copy ran out of memory on 15 GB), 2 of shorter bars. No code of the records changed, only how many run at once.
Goes on from where it stopped: a key in B.csv is not made again. The record's large files are deleted once its line and its copy are written.
Why this can't leak: the same rule, dates and warm-up as the records themselves; nothing after 2026-08-31 is in the windows; the old answers are only copied beside the new."""
import os, sys, warnings; warnings.filterwarnings("ignore"); os.environ["PRICE_SERIES"] = "spot"; [os.environ.setdefault(k, "1") for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")]
import csv, hashlib, json, shutil, subprocess, threading, time
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; REPO = S.parents[1]; COPY = Path("/root/whole/lean"); CS = COPY / S.relative_to(REPO); TMP = Path("/root/whole/tmp"); OUT = H / "B.csv"
sys.path[:0] = [str(CS / "orchestration/common_record/helper"), str(S / "runs/f4_live_backtest")]
import common_record as cr; from live_backtest import book_days
assert str(Path(cr.__file__)).startswith(str(COPY))
LOCK = threading.Lock(); W = json.loads(cr.WINDOWS.read_text()); COINS = cr.coins.common_record_coins(); assert W[-1]["test"]["end"] <= "2026-08-31"
def parts(steps, run, i): f = cr.folders(run, steps); return f["backtests"] / i, f["verdicts"] / i, f["checks"] / i, f["result"] / f"{i}.json"
def head(p): d = pd.read_csv(p, usecols=["coin", "window", "timestamp", "close"]); d = d[d.coin.isin([c + "USD" for c in COINS])]; return d, set(zip(d.coin.str[:-3], d.window.str[1:].astype(int)))
def answer(j): m = {x["measure"]: x for x in j["step6"]["measures"]}; v = lambda k: m.get(k, {}).get("value"); return {"step5": j["step5"]["status"], "t": j["step5"]["statistic"], "step6": j["step6"]["status"], "Sharpe": v("sharpe_min"), "minus holding": v("sharpe_vs_hold_min"), "Calmar": v("calmar_min"), "failed": " ".join(k for k, x in m.items() if not x["passed"])}
def one(q):
    key = q["key"]; run, i = key.split("__", 1); new, old = parts(CS, run, i), parts(S, run, i)
    for p in new: shutil.rmtree(p, ignore_errors=True) if p.is_dir() else p.unlink(missing_ok=True)
    TMP.mkdir(exist_ok=True); n5 = hashlib.md5(key.encode()).hexdigest()[:8]; f = TMP / f"keys_{n5}.json"; f.write_text(json.dumps([key])); t0 = time.time(); r = subprocess.run([sys.executable, str(CS / "orchestration/common_record/helper/common_record.py"), "--register", "--keys-file", str(f), "--shard", "1/1", "--python", sys.executable], cwd=COPY, capture_output=True, text=True, env=os.environ | {"TMPDIR": str(TMP)}); sec = time.time() - t0
    (TMP / f"{n5}.log").write_text(r.stdout + r.stderr)
    if r.returncode or not new[3].exists() or not (new[0] / "chart_bars.csv.gz").exists(): print("NOT MADE", key, (r.stdout + r.stderr)[-1500:], flush=True); return None
    plan = cr.find_plan(run, i, CS)[0]; bar = cr.header_fields(plan.read_text())["data-bar"]; z = cr.coin_windows(W, COINS, cr.coins.usable, cr.coins.plan_warmup(sys.executable, plan.with_name(plan.stem + "_config.json"), bar), None, bar)
    a, have = head(new[0] / "chart_bars.csv.gz"); b, had = head(old[0] / "chart_bars.csv.gz"); ask = {(c, k) for c in COINS for k in z[c][0]}; why = Counter(str(t).split(":")[0] for c in COINS for t, l in z[c][1].items() for _ in l); hole = sorted(ask - have)
    n, o = book_days(new[0], COINS), book_days(old[0], COINS); wi = pd.Series({d: k for k, w in enumerate(W, 1) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); j = n.merge(o, on=["day", "coin"], suffixes=("", "_o")); j["w"] = j.day.map(wi); j["g"], j["p"] = (j.ret - j.ret_o).abs(), (j.prev_pos - j.prev_pos_o).abs(); bad = j[(j.g > 1e-5) | (j.p > 1e-5)]
    m = a.merge(b, on=["coin", "window", "timestamp"], suffixes=("", "_o")); oldj, newj = answer(json.loads(old[3].read_text())), answer(json.loads(new[3].read_text())); both = have & had; days_old = sum(1 for c, d in zip(o.coin, o.day) if (c[:-3] if c.endswith("USD") else c, wi.get(d)) in both)
    line = {"group": q["group"], "key": key, "bar": bar, "asked": len(ask), "present": len(ask & have), "complete": "no" if hole else "yes", "reasons": "; ".join(f"{k} {v}" for k, v in sorted(why.items())), "holes": " ".join(f"{c}-w{k}" for c, k in hole[:20]), "present then": len(had), "then only": len(had - have)}
    for k in oldj: line |= {f"{k} then": oldj[k], f"{k} now": newj[k]}
    line |= {"windows in both": len(both), "days in both": len(j), "days of these missing": days_old - len(j), "same days": "yes" if bad.empty and days_old == len(j) else "no", "windows that differ": len(bad[["coin", "w"]].drop_duplicates()), "days that differ": len(bad), "largest gap, gain": float(j.g.max()), "largest gap, position": float(j.p.max()), "closes that differ": int((m.close - m.close_o).abs().gt(1e-9 * m.close.abs()).sum()), "seconds": round(sec)}
    D = H / "days/B"; D.mkdir(parents=True, exist_ok=True); x = n[["day", "coin", "ret", "prev_pos", "turn"]].rename(columns={"turn": "traded"}); x.to_csv(D / f"{key}.csv.gz", index=False, float_format="%.6g", date_format="%Y-%m-%d", compression={"method": "gzip", "mtime": 0})
    size = sum(p.stat().st_size for p in new[0].rglob("*") if p.is_file()); shutil.rmtree(new[0])
    with LOCK:
        L = pd.read_csv(OUT) if OUT.exists() else pd.DataFrame(); pd.concat([L, pd.DataFrame([line])]).to_csv(OUT, index=False)
        if "--push" in sys.argv: subprocess.run(["bash", str(H / "push_b.sh")])
    print(time.strftime("%H:%M UTC", time.gmtime()), {k: line[k] for k in ("key", "bar", "asked", "present", "complete", "step5 then", "step5 now", "t then", "t now", "step6 then", "step6 now", "Sharpe then", "Sharpe now", "Calmar then", "Calmar now", "same days", "windows that differ", "largest gap, gain", "largest gap, position", "closes that differ", "seconds")}, f"{size / 1e9:.2f} GB", flush=True); return line
if __name__ == "__main__":
    J = [q for q in csv.DictReader(open(H / "jobs.csv")) if q["part"] == "B" and (q["group"] in sys.argv[1:] or q["key"] in sys.argv[1:])]; done = set(pd.read_csv(OUT).key) if OUT.exists() else set(); J = [q for q in J if q["key"] not in done]; print(len(J), "records to make", flush=True)
    def safe(q):
        try: one(q)
        except BaseException as e: print("FAILED", q["key"], type(e).__name__, str(e)[:400], flush=True)
    for daily, n in ((False, 2), (True, 4)):
        with ThreadPoolExecutor(n) as ex: list(ex.map(safe, [q for q in J if (q["bar"] == "1d") == daily]))
    print("END", flush=True)
