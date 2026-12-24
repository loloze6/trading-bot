"""The honest replay from 2022 with each coin's and year's own cost (fast/spread/by_coin.csv, measured on Kraken Futures' public order events) in place
of 9.5 bps everywhere. Positions unchanged; 82 % of the trades sent; funding in; sized to a 20 % worst fall.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/cost_by_year.py
A coin with no figure in a year (not listed yet: its trades there are on spot prices) takes its next year's. Orders of 2,500 USD: 0.65 bps less in 2022 and 2023,
the bias measured by spread. Fee taken as 5 bps in every year (not checked for 2022 and 2023). Why this can't leak: costs charged after the fact, nothing is chosen."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE / "fast")]
import fast, traded as T
C = pd.read_csv(HERE / "fast/spread/by_coin.csv", index_col=0); num = lambda s: pd.to_numeric(s.astype(str).str.split("±").str[0].str.strip(), errors="coerce")
Y = [2022, 2023, 2024, 2025, 2026]; small = pd.DataFrame({y: num(C[str(y)]) for y in Y}).bfill(axis=1); large = pd.DataFrame({y: num(C[f"{y}, 2,500"]) - (.65 if y < 2024 else 0) for y in Y}).bfill(axis=1)
x = pd.read_csv(HERE / "fast/bot_positions_from_2022.csv.gz", parse_dates=["day"]); assert set(x.coin) <= set(small.index), set(x.coin) - set(small.index)
F = fast.cs.funding(pd.date_range(x.day.min(), x.day.max()), sorted(x.coin.unique())).stack(); f = F.reindex(pd.MultiIndex.from_arrays([x.day, x.coin])).to_numpy(); f = np.where(np.isnan(f), .000237, f)
def book(c, rows=slice(None)): return (x.gross - x.traded * c * 1e-4 * T.SENT - x.held * f)[rows].groupby([x.day[rows], x.coin[rows]]).sum().groupby(level=0).mean()
own = lambda t: t.stack().reindex(pd.MultiIndex.from_arrays([x.coin, x.day.dt.year])).to_numpy()
ref = pd.read_csv(HERE / "fast/bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]["2022":]; assert (book(9.5) - ref).abs().max() < 1e-6
out = {}
for n, c in (("9.5 bps everywhere", 9.5), ("each coin's and year's, 250 USD orders", own(small)), ("each coin's and year's, 2,500 USD orders", own(large))):
    assert not np.isnan(c).any(); d = book(c); l = T.line(d); a = pd.Series(np.broadcast_to(c, len(x)), x.index)
    out[n] = {k: l[k] for k in ("yearly", "sharpe", "sharpe from 2025")} | {"bps paid by year": {int(y): round(float((a * x.traded)[g].sum() / x.traded[g].sum()), 1) for y, g in x.groupby(x.day.dt.year).groups.items()},
        "sharpe by year": {int(y): round(float(g.mean() / g.std() * 365 ** .5), 2) for y, g in d.groupby(d.index.year)}, "sharpe by bar, alone": {b: round(float((lambda s: s.mean() / s.std() * 365 ** .5)(book(c, x.bar == b))), 2) for b in ("1d", "4h", "1h")}}
    print(n, json.dumps(out[n]))
(HERE / "cost_by_year.json").write_text(json.dumps(out, indent=1) + "\n")
