"""How far are the written daily moves from the true ones, for the two coins priced under 6 decimals' reach?   VENV_PYTHON closes/shib.py   -> closes/cheap.md
From the price files only (kraken_<COIN>USD_1d and _1h), by year, to 2026-08-31: move of the close rounded to 6 decimals against the true move. Middle day, one in ten worse, the worst; and the rounded holding Sharpe beside the true one. No record is read. Why this can't leak: past prices, nothing decided."""
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; D = H.parents[5] / "trading-bot/local_data"; L = []; sh = lambda x: x.mean() / x.std() * 365 ** .5
for c in ("PEPE", "SHIB"):
    for bar in ("1d", "1h"):
        d = pd.read_csv(D / f"kraken_{c}USD_{bar}.csv", usecols=["timestamp", "close"]); d["t"] = pd.to_datetime(d.timestamp); d = d[d.t < "2026-09-01"].set_index("t").close; a, b = d.pct_change(), d.round(6).replace(0, np.nan).pct_change(); e = 100 * (a - b).abs()
        for y, g in e.groupby(e.index.year): r = {"coin": c, "bar": bar, "year": y, "price, middle": f"{d[d.index.year == y].median():.8f}", "true move, middle, %": round(100 * a[a.index.year == y].abs().median(), 2), "error, middle, points": round(g.median(), 2), "one in ten": round(g.quantile(.9), 1), "worst": round(g.max(), 1)}; r |= {"holding's Sharpe, true; rounded": f"{sh(a[a.index.year == y]):.2f}; {sh(b[b.index.year == y]):.2f}" if bar == "1d" else ""}; L.append(r)
T = pd.DataFrame(L); s = "| " + " | ".join(T.columns) + " |\n|" + "---|" * T.shape[1] + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in T.itertuples(index=False)) + "\n"; (H / "cheap.md").write_text("Made by `shib.py`.\n\n" + s); print(s)
