"""Fix of RSIPullbackComponent (2026-12-04): step 5 and step 6 of each rerun book, as recorded, rerun by the base code,
rerun by the fix (rerun.sh's two DEST folders). Also the forecasts of every coin-window, base against fix.
Run: VENV_PYTHON compare.py BASE_DEST FIX_DEST OUT.json"""
import glob, gzip, json, sys
from pathlib import Path
import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
base, fix, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
RUN = {"_1d": "paying_rerun_run", "_1h": "retest_1h_run"}


def s5(p):
    if not p.exists():
        return None
    r = json.loads(p.read_text())
    m = r.get("main_measure") or {}
    return {"status": r.get("status"), "value": m.get("value"), "t": (m.get("statistic") or {}).get("value")}


def s6(p):
    if not p.exists():
        return None
    r = json.loads(p.read_text())
    return {"status": r.get("status"), **{m["measure"]: m["value"] for m in r.get("measures", [])}}


def metrics(rec):
    rows = {}
    for f in sorted(glob.glob(str(rec / "*" / "w*" / "metrics.json"))):
        m = json.loads(Path(f).read_text())
        k = "/".join(Path(f).parts[-3:-1])
        rows[k] = {"trades": m["core"].get("trade_count"), "net": m["core"].get("net_return_pct")}
    return rows


res = []
for rec in sorted(p for p in (fix / "backtests").iterdir() if p.is_dir()):
    rid = rec.name
    run = RUN[rid[-3:]]
    row = {"book": rid, "run": run,
           "step5": {"recorded": s5(STEPS / "05_verification" / run / "verdicts" / rid / "result.json"),
                     "base": s5(base / "verdicts" / rid / "result.json"), "fix": s5(fix / "verdicts" / rid / "result.json")},
           "step6": {"recorded": s6(STEPS / "06_profitability" / run / "checks" / rid / "result.json"),
                     "base": s6(base / "checks" / rid / "result.json"), "fix": s6(fix / "checks" / rid / "result.json")}}
    mb, mf = metrics(base / "backtests" / rid), metrics(rec)
    row["coin_windows"] = {"base": len(mb), "fix": len(mf),
                           "trades_differ": sum(mb[k] != mf.get(k) for k in mb),
                           "trades_base": sum((v["trades"] or 0) for v in mb.values()),
                           "trades_fix": sum((v["trades"] or 0) for v in mf.values())}
    res.append(row)
    print(json.dumps(row))
out.write_text(json.dumps(res, indent=1))
