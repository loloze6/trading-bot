"""Two checks: held.py's plain book, coin by coin, against check.py's months; and the middle coin against BTC in 2019 to 2021 (spot, 59 most traded of 1 January).   VENV_PYTHON -W ignore later/held/before.py   -> later/held/tables/before.json
Why this can't leak: years that are over; each list uses the 90 days before."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H)]; import held as h
PC, PV, SC, SV, F = h.tables(); d, c = h.book(PC, PV, F, "2022-01-01", "2026-08-31"); a = 100 * c.pnl.groupby(c.s.dt.year).sum(); k = json.loads((H / "tables/check.json").read_text())["the 60"]["moves + funding, sum of the months by year, %"]; print("moves + funding by year, held.py:", a.round(1).to_dict(), "| check.py:", k); assert max(abs(a[int(y)] - v) for y, v in k.items()) < .15; out = {"largest gap to check.py, points a year": round(max(abs(a[int(y)] - v) for y, v in k.items()), 2)}
D1 = pd.Timedelta("1D"); born = SC.apply(pd.Series.first_valid_index)
for y in range(2019, 2027):
    s = pd.Timestamp(f"{y}-01-01"); e = min(pd.Timestamp(f"{y}-12-31"), h.END); L = [p for p in SV[s - 90 * D1:s - D1].sum().sort_values(ascending=False).index if pd.notna(born[p]) and born[p] <= s - 90 * D1 and pd.notna(SC.at[s - D1, p]) and p != "BTCUSDT"][:59]; g = pd.Series({p: SC[p][s:e].dropna().iloc[-1] / SC.at[s - D1, p] - 1 for p in L}); b = SC.BTCUSDT[e] / SC.BTCUSDT[s - D1] - 1; out[str(y)] = {"coins": len(L), "BTC %": round(100 * b), "middle %": round(100 * g.median()), "average %": round(100 * g.mean()), "above BTC, of 100": round(100 * (g > b).mean()), "doubled": int((g > 1).sum())}; print(y, out[str(y)])
(H / "tables/before.json").write_text(json.dumps(out, indent=1) + "\n")
