"""Does a chosen strategy's gap to its box peers (combine's return in a box) on 2016-2021 carry into 2022-2026?
Today's 16 chosen on the 122 candidates of v8; one row per (strategy, box) with at least one peer in both periods.
    VENV_PYTHON reasoning/replay/validation/box_change_e1/persistence.py"""
import json, sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
H = Path(__file__).resolve().parent
ST = H.parents[3]
sys.path[:0] = [str(ST / "reasoning/replay/helper/parts"), str(ST / "common")]
import admission as ad, portfolio_book as pb  # noqa: E402
import numpy as np, pandas as pd  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

class period:
    def __init__(s, a, b): s.a, s.b = pd.Timestamp(a), pd.Timestamp(b)
    def __enter__(s):
        s.old = ad.cb.bx.coin_days
        ad.cb.bx.coin_days = lambda r: (lambda x: x if x is None else x[(x.day >= s.a) & (x.day < s.b)].reset_index(drop=True))(s.old(r))
    def __exit__(s, *e): ad.cb.bx.coin_days = s.old

rows = {r["key"]: r for r in json.loads((ad.cb.REG / "books.json").read_text())}
built = json.loads((ad.up.PORTFOLIOS / "v8" / "portfolio.json").read_text())["candidates"]
cells = ad.up.cells(rows, built)
today, _ = ad.select(built, rows, cells)
keys = list(today)
placed = cells[cells.in_boxes & cells.key.isin(keys)]
gain = {}
for name, a, b in (("early", "2000-01-01", "2022-01-01"), ("late", "2022-01-01", "2100-01-01")):
    with period(a, b):
        g = ad.up.cells(rows, keys)
    gain[name] = {(k, p, s): x for k, p, s, x in zip(g.key, g.regime, g.box_side, g["return"]) if x == x and x is not None}
out = []
for k, p, s in zip(placed.key, placed.regime, placed.box_side):
    peers = [q for q in keys if q != k and ((placed.key == q) & (placed.regime == p) & (placed.box_side == s)).any()]
    row = {"strategy": pb.short(k), "box": f"{p} {s}", "peers": len(peers)}
    for n in ("early", "late"):
        pv = [gain[n][(q, p, s)] for q in peers if (q, p, s) in gain[n]]
        x = gain[n].get((k, p, s))
        row[f"gap_{n}_bp"] = None if x is None or not pv else round((x - np.mean(pv)) * 1e4, 2)
    out.append(row)
d = pd.DataFrame(out).dropna()
rho, pv = spearmanr(d.gap_early_bp, d.gap_late_bp)
same_sign = float(((d.gap_early_bp < 0) == (d.gap_late_bp < 0)).mean())
below = d[d.gap_early_bp < 0]
res = {"pairs": len(d), "rank_correlation": round(float(rho), 3), "p_value": round(float(pv), 3),
       "same_sign_share": round(same_sign, 3),
       "below_early_then_below_late": f"{int((below.gap_late_bp < 0).sum())} of {len(below)}",
       "rows": d.to_dict("records")}
(H / "persistence.result.json").write_text(json.dumps(res, indent=1) + "\n")
print({k: v for k, v in res.items() if k != "rows"})
