"""B18 (runs/B18_RUN.md): the 13 short candidates (topics/b17_review/families.json), unchanged, judged by the bot's
backtest on the calmer half of the coins against the wilder half. No model call.

For each strategy: step 4 on the 25 portfolio coins (common_record's own `backtest`, unchanged; local, not committed);
then, window by window, the coins that ran the window are ranked by their swing (the standard deviation of their daily
returns over the 365 days before the window's first day, at least 180 of them) and split at the median: the calmer
half, the wilder half (a coin at the median, or without a swing yet, is in neither). Steps 5 (the strategy's own stored
measure.py, as a run does: the direction check) and 6 are applied to all the coin-windows, to the calmer half's and to
the wilder half's. One small file per strategy in halves/ (committed).

WHY THIS CANNOT LEAK: steps 4, 5 and 6 are called unchanged; a half is a folder of links to some of the record's
windows; a window's split reads closes before the window's first day only. No final coin is read.

  python3 shorts_by_swing.py --shard i/n --python VENV_PYTHON [--work DIR]
"""
import argparse, json, os, subprocess, sys, tempfile, time
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "common_record" / "helper"))
import coins  # noqa: E402
import common_record as cr  # noqa: E402

OUT = HERE / "halves"
FAMILY = "falling or choppy markets, short"


def strategies():
    fam = json.loads((HERE.parent / "b17_review" / "families.json").read_text())
    return sorted(k for k, v in fam.items() if v == FAMILY)


def swings(windows):
    """{(coin, K): the coin's swing over the 365 days before window K's first day} (None when under 180 days)."""
    out = {}
    for c in coins.portfolio_group():
        d = pd.read_csv(coins.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        day = pd.to_datetime(d.timestamp.astype(str).str[:10])
        ret = d.close.astype(float).pct_change()
        for k, w in enumerate(windows, 1):
            start = pd.Timestamp(w["test"]["start"][:10])
            r = ret[(day < start) & (day >= start - pd.Timedelta(days=365))].dropna()
            out[(c, k)] = float(r.std()) if len(r) >= 180 else None
    return out


def split(record, sw):
    """(all, calmer, wilder): lists of (coin, K) among the record's coin-windows."""
    ran = [(p.parent.parent.name[:-3], int(p.parent.name[1:])) for p in record.glob("*/w*/bars.csv.gz")]
    calm, wild = [], []
    for k in sorted({k for _, k in ran}):
        cs = sorted((sw[(c, kk)], c) for c, kk in ran if kk == k and sw.get((c, kk)) is not None)
        if len(cs) < 2:
            continue
        med = pd.Series([s for s, _ in cs]).median()
        calm += [(c, k) for s, c in cs if s < med]
        wild += [(c, k) for s, c in cs if s > med]
    return ran, calm, wild


def judge(plan, measure, python, record, pairs, du, tmp):
    """Steps 5 and 6 on the record's coin-windows in pairs."""
    root = Path(tempfile.mkdtemp(dir=tmp))
    sub = root / "records" / plan.stem
    sub.mkdir(parents=True)
    (sub / "config.json").write_bytes((record / "config.json").read_bytes())
    (sub / "data_use.json").write_text(json.dumps(du))
    for c, k in pairs:
        (sub / f"{c}USD").mkdir(exist_ok=True)
        os.symlink(record / f"{c}USD" / f"w{k}", sub / f"{c}USD" / f"w{k}")
    r5 = subprocess.run([sys.executable, str(STEPS / "05_verification/helper/make_verdict.py"), str(plan), "--python", python,
                         "--records-root", str(root / "records"), "--verdicts-dir", str(root / "verdicts"),
                         "--measure", str(measure)], capture_output=True, text=True)
    r6 = subprocess.run([sys.executable, str(STEPS / "06_profitability/helper/check_profitability.py"), str(sub),
                         "--checks-dir", str(root / "checks")], capture_output=True, text=True)
    v, c = cr.load(root / "verdicts" / plan.stem / "result.json"), cr.load(root / "checks" / plan.stem / "result.json")
    st = ((v or {}).get("main_measure") or {}).get("statistic")
    return {"coin_windows": len(pairs), "coins": len({c for c, _ in pairs}),
            "step5": (v or {}).get("status", "no verdict: " + (r5.stdout + r5.stderr)[-200:]),
            "t": st.get("value") if isinstance(st, dict) else None,
            "direction_agrees": ((v or {}).get("direction_check") or {}).get("agrees"),
            "step6": (c or {}).get("status", "not checked: " + (r6.stdout + r6.stderr)[-200:]),
            "measures": (c or {}).get("measures"), "informative": (c or {}).get("informative")}


def one(key, python, work):
    run, rid = key.split("/", 1)
    out = OUT / f"{run}__{rid}.json"
    if out.exists():
        return
    stored = json.loads((STEPS / "orchestration" / "common_record" / run / f"{rid}.json").read_text())
    plan = STEPS / stored["plan"]
    measure = STEPS / stored.get("measure", f"05_verification/{run}/verdicts/{rid}/measure.py")
    windows = json.loads(cr.WINDOWS.read_text())
    record = work / "records" / run / rid
    t0 = time.time()
    if not cr.ran(record):
        print(cr.backtest(plan, python, record, windows, coins.portfolio_group())[:300], flush=True)
    if not cr.ran(record):          # nothing ran (the engine stopped on every coin): no result file, say so
        print(f"{key}: NOT RUN: see {record / 'run.md'}", flush=True)
        return
    du = coins.new_data_use("b18", python)
    tmp = work / f"tmp_{os.getpid()}"
    tmp.mkdir(parents=True, exist_ok=True)
    every, calm, wild = split(record, swings(windows))
    res = {"key": key, "stored": {"step5": stored["step5"]["status"], "t": stored["step5"]["statistic"], "step6": stored["step6"]["status"]},
           "all": judge(plan, measure, python, record, every, du, tmp),
           "calmer": judge(plan, measure, python, record, calm, du, tmp),
           "wilder": judge(plan, measure, python, record, wild, du, tmp),
           "calmer_coins_by_window": {str(k): sorted(c for c, kk in calm if kk == k) for k in sorted({k for _, k in calm})},
           "seconds": round(time.time() - t0, 1)}
    OUT.mkdir(exist_ok=True)
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(f"{key}: " + "; ".join(f"{h}: {res[h]['step5']} (t {res[h]['t']:.2f}), {res[h]['step6']}, {res[h]['coin_windows']} coin-windows"
                                 for h in ("all", "calmer", "wilder") if res[h]["t"] is not None) + f"; {res['seconds']:.0f} s", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--shard", default="1/1")
    a.add_argument("--python", required=True)
    a.add_argument("--work", type=Path, default=Path.home() / "b18_work")
    args = a.parse_args()
    i, n = (int(x) for x in args.shard.split("/"))
    for key in strategies()[i - 1::n]:
        one(key, args.python, args.work)


if __name__ == "__main__":
    main()
