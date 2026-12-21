"""Iteration 37 (b): v8 and v24 as built (books and weights as stored), on today's common records: the yearly return at
a 20 % fall and the Sharpe over all windows, over 9-32, 2022-25 and 2026. Descriptive (chosen on all years).
Why this cannot leak: it measures stored portfolios on finished records; nothing is chosen.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F, iter7_pool as I7  # noqa: E402
import combine as cb  # noqa: E402
res = {}
for v in ("v8", "v24"):
    w = {b["key"]: b["weight"] for b in json.loads((F.up.PORTFOLIOS / v / "portfolio.json").read_text())["books"]}
    d = F.portfolio(w); r = {}
    for p, Wp in {"all 1-32": range(1, 33), "9-32": range(9, 33), "19-30": range(19, 31), "31-32 (2026)": range(31, 33)}.items():
        x = I7.on(d, frozenset(Wp)); r[p] = {"at20": I7.at20(x), "sharpe": round(cb.sharpe(x), 3)}
    res[v] = r
print(json.dumps(res, indent=1)); (Path(__file__).resolve().parent / "iter37b_v8_stored.json").write_text(json.dumps(res, indent=1))
