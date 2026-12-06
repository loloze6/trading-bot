"""Data 2026 16 coins (2026-12-06): the 5 hour-level books of v8 and v16, common records before (2026 hours of 6 coins)
and after (2026 hours of the 16 present coins): coin-windows, step 5's verdict and main measure, step 6's status and measures. Reads the result
files (orchestration/common_record/<run>/<id>.json); BEFORE_DIR holds the earlier ones, moved aside before the rerun.
Run: python3 books_before_after.py BEFORE_DIR KEYS_JSON -> books_before_after.json, and a table printed."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
before_dir, keys = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text())


def measures(r):
    return {m.get("measure"): m.get("value") for m in (r.get("step6") or {}).get("measures") or [] if isinstance(m, dict)}


rows = []
for k in keys:
    run, rid = k.split("__", 1)
    b = json.loads((before_dir / k / "result").read_text())
    p = STEPS / "orchestration" / "common_record" / run / f"{rid}.json"
    a = json.loads(p.read_text()) if p.exists() else None
    row = {"key": k, "cw": [b["windows_run"], a and a["windows_run"]],
           "step5": [b["step5"]["status"], a and a["step5"]["status"]],
           "step5_main": [b["step5"]["main"], a and a["step5"]["main"]],
           "step5_statistic": [b["step5"]["statistic"], a and a["step5"]["statistic"]],
           "step6": [b["step6"]["status"], a and a["step6"]["status"]],
           "step6_measures": [measures(b), a and measures(a)]}
    rows.append(row)
(HERE / "books_before_after.json").write_text(json.dumps(rows, indent=1))


def f(x):
    return f"{x:+.2f}" if isinstance(x, (int, float)) else str(x)


print("| Book | Coin-windows | Step 5 | Step 5 statistic | Step 6 | Sharpe | minus holding | Calmar |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    mb, ma = r["step6_measures"][0], r["step6_measures"][1] or {}
    sh, mh, ca = "sharpe_min", "sharpe_vs_hold_min", "calmar_min"
    print(f"| {r['key'].split('__')[1][:34]} | {r['cw'][0]} → {r['cw'][1]} | {r['step5'][0]} → {r['step5'][1]} | "
          f"{f(r['step5_statistic'][0])} → {f(r['step5_statistic'][1])} | {r['step6'][0]} → {r['step6'][1]} | "
          f"{f(mb.get(sh))} → {f(ma.get(sh))} | {f(mb.get(mh))} → {f(ma.get(mh))} | {f(mb.get(ca))} → {f(ma.get(ca))} |")
