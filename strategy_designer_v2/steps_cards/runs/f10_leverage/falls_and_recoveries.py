"""F10, the operator's question (2026-12-07): if the account falls, does it come back, and how long does it take? On
the hourly account of leverage_measured.py (v8, common records, the live factors): every fall deeper than 10 %, from its
peak to its bottom, and the time back to the peak (None: not back by the records' end). Writes falls_and_recoveries.json.

Why this cannot leak: it reads the account's past values only; it decides nothing.

  VENV_PYTHON falls_and_recoveries.py
"""
import json, runpy, warnings
from pathlib import Path
import pandas as pd

warnings.simplefilter("ignore")
HERE = Path(__file__).resolve().parent
g = runpy.run_path(str(HERE / "leverage_measured.py"))
NET, COV, RET, sz25, sz20 = g["NET"], g["COV"], g["RET"], g["sz25"], g["sz20"]


def account(cf, corr, mdd, coins):
    have = [c for c in coins if c in NET]
    f = pd.Series({c: cf[c] for c in have}) * corr * mdd
    return (1 + (NET[have] * f * RET[have]).where(COV[have]).mean(axis=1).fillna(0)).cumprod()


def falls(eq, deeper=0.10):
    peak, out, i = eq.cummax(), [], 0
    dd = 1 - eq / peak
    under = dd > 0
    start = None
    for t, u in under.items():
        if u and start is None:
            start = t
        if not u and start is not None:
            seg = dd[start:t]
            if seg.max() > deeper:
                out.append((start, seg.idxmax(), t, seg.max()))
            start = None
    if start is not None and dd[start:].max() > deeper:
        out.append((start, dd[start:].idxmax(), None, dd[start:].max()))
    return [{"from": str(a)[:10], "bottom": str(b)[:10], "back": str(c)[:10] if c is not None else None,
             "fall": round(float(m), 3), "days_down": (b - a).days,
             "days_to_recover": (c - b).days if c is not None else None,
             "days_peak_to_peak": (c - a).days if c is not None else None} for a, b, c, m in out]


out = {"research_25": falls(account(sz25["coin_factor"], sz25["correlation_factor"], sz25["max_drawdown_factor"], list(sz25["coin_factor"]))),
       "live_20": falls(account(sz20["coin_scaling"]["coin_scalar"], sz20["coin_scaling"]["correlation_factor"], sz20["size"], sz20["coins"]))}
(HERE / "falls_and_recoveries.json").write_text(json.dumps(out, indent=1) + "\n")
for k, v in out.items():
    print(k)
    for r in v:
        print(" ", r)
