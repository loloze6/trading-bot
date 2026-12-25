"""Steps 5 and 6 of a common record with the TRUE prices put back in its bars.   VENV_PYTHON -W ignore closes/truecloses.py COPY PART [KEYS_FILE]   -> closes/PART.csv      (COPY: a copy of the repository, outside your clone, whose records still hold <COIN>/wK/bars.csv.gz)
Why: trading-bot/reporting/run_artifact.py, write_bars_csv, rounds every price to 6 decimals; PEPE's close then jumps by -50 or +100 %. Gains, positions and forecasts are right. Step 5's measure.py and step 6's "minus holding" read that close.
What it does, for each common record of the copy with bars (or the keys listed, a JSON list or a line a key): (1) step 5 (make_verdict.py --measure, the record's own measure.py: no model call) and step 6 (check_profitability.py) on the record as written; (2) the same on a twin of it, <run>/common_true/, where open, high, low, close of every coin are replaced by the price file's own (the file the engine reads for that bar), only if the written one is that price rounded to 6 decimals; else it is left and counted. Everything else is a link to the record. The twin is deleted after. It writes nowhere but in the COPY's common_true folders and closes/PART.csv.
Proof wanted at each record: "as written" gives the t the record's own result has.
Used on the six records of part B that v28 holds only (the study session, 2026-12-25: not for the other parts).
A record already in PART.csv is not read again. Coins: only those of common_record_coins(), checked.
Why this can't leak: the same bars at the same times, with the digits they had when the engine read them."""
import json, os, re, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; COPY, PART = Path(sys.argv[1]).resolve(), sys.argv[2]; S = COPY / "strategy_designer_v2/steps_cards"; assert not str(H).startswith(str(COPY)), "give the copy, not this clone"
os.environ["PRICE_SERIES"] = "spot"; sys.path[:0] = [str(S / "orchestration/common_record/helper")]; import common_record as cr; COINS = {c + "USD" for c in cr.coins.common_record_coins()}; PX = ["open", "high", "low", "close"]; _f = {}
def file(sym, bar):
    if (sym, bar) not in _f: d = pd.read_csv(cr.coins.bar_file(sym[:-3], bar), usecols=["timestamp", *PX]); d.index = pd.to_datetime(d.timestamp, utc=True, format="ISO8601"); _f[sym, bar] = d.loc[~d.index.duplicated(), PX]
    return _f[sym, bar]
def twin(rec, new, bar):
    n = {"prices put back": 0, "prices left, not the file's": 0, "largest wrong move, %": 0.}; shutil.rmtree(new, ignore_errors=True); new.mkdir(parents=True)
    for p in rec.iterdir():
        if not p.is_dir(): (new / p.name).symlink_to(p); continue
        if p.name not in COINS: raise SystemExit(f"a coin outside the common records: {p.name}")
        t = file(p.name, bar)
        if t.close.min() >= .1: (new / p.name).symlink_to(p); continue      # 6 decimals are then 5 digits or more
        (new / p.name).mkdir()
        for w in p.iterdir():
            f = w / "bars.csv.gz"
            if not f.exists(): (new / p.name / w.name).symlink_to(w); continue
            (new / p.name / w.name).mkdir(); [(new / p.name / w.name / q.name).symlink_to(q) for q in w.iterdir() if q.name != f.name]; d = pd.read_csv(f, low_memory=False); x = t.reindex(pd.DatetimeIndex(pd.to_datetime(d.timestamp, utc=True, format="ISO8601")))
            old = d.close.pct_change()
            for c in [c for c in PX if c in d]: v = x[c].to_numpy(); ok = (abs(v - d[c].to_numpy(float)) <= 5.1e-7); n["prices put back"] += int(ok.sum()); n["prices left, not the file's"] += int((~ok).sum()); d[c] = d[c].astype(float).where(~ok, v)
            n["largest wrong move, %"] = max(n["largest wrong move, %"], round(100 * float((old - d.close.pct_change()).abs().max()), 1)); d.to_csv(new / p.name / w.name / f.name, index=False, compression={"method": "gzip", "compresslevel": 1})
    return n
def answers(plan, root, measure, tmp):
    e = os.environ | {"TMPDIR": str(tmp)}; a = subprocess.run([sys.executable, str(S / "05_verification/helper/make_verdict.py"), str(plan), "--python", sys.executable, "--records-root", str(root), "--verdicts-dir", str(tmp / "v"), "--measure", str(measure)], capture_output=True, text=True, env=e); b = subprocess.run([sys.executable, str(S / "06_profitability/helper/check_profitability.py"), str(root / plan.stem), "--checks-dir", str(tmp / "c")], capture_output=True, text=True, env=e)
    v, c = tmp / "v" / plan.stem / "result.json", tmp / "c" / plan.stem / "result.json"; assert v.exists() and c.exists(), (a.stdout + a.stderr + b.stdout + b.stderr)[-800:]
    v, c = json.loads(v.read_text()), json.loads(c.read_text()); s = v["main_measure"].get("statistic"); m = {q["measure"]: q["value"] for q in c["measures"]}; return {"step5": v["status"], "t": s.get("value") if isinstance(s, dict) else None, "main": v["main_measure"]["value"], "step6": c["status"], "minus holding": m["sharpe_vs_hold_min"], "Sharpe": m["sharpe_min"]}
def one(key):
    run, i = key.split("__", 1); f = cr.folders(run, S); plan, measure, _ = cr.find_plan(run, i, S); rec = f["backtests"] / i; bar = cr.header_fields(plan.read_text())["data-bar"]; root = S / "04_backtest" / run / "common_true" / "backtests"; own = json.loads((f["result"] / f"{i}.json").read_text())
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "a").mkdir(); (Path(t) / "b").mkdir(); a = answers(plan, f["backtests"], measure, Path(t) / "a"); n = twin(rec, root / i, bar)
        try: b = answers(plan, root, measure, Path(t) / "b")
        finally: shutil.rmtree(root / i)
    o = {"key": key, "bar": bar, "t, the record's own": own["step5"]["statistic"]}
    for k in a: o |= {f"{k}, rounded": a[k], f"{k}, true": b[k]}
    o |= {"step 5 turns": a["step5"] != b["step5"], "step 6 turns": a["step6"] != b["step6"], **n}; return o
def main():
    out = H / f"{PART}.csv"; T = pd.read_csv(out) if out.exists() else pd.DataFrame(); done = set(T.key) if len(T) else set()
    if len(sys.argv) > 3: s = Path(sys.argv[3]).read_text(); K = json.loads(s) if s.lstrip().startswith("[") else s.split()
    else: K = sorted({f"{p.parents[4].name}__{p.parents[1].name}" for p in S.glob("04_backtest/*_run/common/backtests/*/BTCUSD/w1")} | {f"{p.parents[3].name}__{p.parent.name}" for p in S.glob("04_backtest/*_run/common/backtests/*/run.md")})
    K = [k for k in K if k not in done and "__" in k]
    for k in K:
        r, i = k.split("__", 1); rec = S / "04_backtest" / r / "common/backtests" / i
        if not any(rec.glob("*/w*/bars.csv.gz")) or not (S / "orchestration/common_record" / r / f"{i}.json").exists(): print("no bars or no result, left out:", k); continue
        try: o = one(k)
        except BaseException as e: print("FAILED", k, type(e).__name__, str(e)[-600:], flush=True); continue
        T = pd.concat([T, pd.DataFrame([o])], ignore_index=True); T.to_csv(out, index=False); print({q: (round(v, 3) if isinstance(v, float) else v) for q, v in o.items()}, flush=True)
    print(len(T), "records in", out)
if __name__ == "__main__": main()
