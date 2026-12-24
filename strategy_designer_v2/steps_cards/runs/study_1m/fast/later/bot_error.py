"""The bot's gain a dollar traded, old against later coins, with its error: 30-day blocks drawn again 5,000 times, both sides on the same days.   VENV_PYTHON -W ignore later/bot_error.py   -> later/tables/bot_error.json
Why this can't leak: a description of the bot's finished replay, 2022-01 to 2026-08."""
import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; b = pd.read_csv(H.parent / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); G = {"BTC ETH LTC XRP BCH": ["BTC", "ETH", "LTC", "XRP", "BCH"], "XMR ZEC": ["XMR", "ZEC"], "ZEC": ["ZEC"]}; b["g"] = "later 18"; out = {}; g = np.random.default_rng(0)
for a, z in (("2022", "2022"), ("2023", "2024"), ("2025", "2026-08")):
    x = b.set_index("day").loc[a:z]; D = x.index.unique().sort_values(); S = {}
    for n, cs in list(G.items()) + [("later 18", None)]: k = x[x.coin.isin(cs)] if cs else x[~x.coin.isin(sum(G.values(), []))]; S[n] = k.groupby(level=0)[["gross", "traded"]].sum().reindex(D).fillna(0).to_numpy()
    n = len(D); st = g.integers(0, n - 30, (5000, n // 30 + 1)); ix = (st[:, :, None] + np.arange(30)).reshape(5000, -1)[:, :n]; f = lambda v: 1e4 * v[ix, 0].sum(1) / v[ix, 1].sum(1); d = {k: f(v) for k, v in S.items()}
    out[f"{a} to {z}"] = {k: f"{1e4 * v[:, 0].sum() / v[:, 1].sum():.1f} ({d[k].std():.1f})" for k, v in S.items()} | {"later less the five old, 5 to 95 of 100": "{:.1f} to {:.1f}".format(*np.quantile(d["later 18"] - d["BTC ETH LTC XRP BCH"], [.05, .95])), "later less XMR ZEC": "{:.1f} to {:.1f}".format(*np.quantile(d["later 18"] - d["XMR ZEC"], [.05, .95]))}
print(pd.DataFrame(out).to_string()); (H / "tables/bot_error.json").write_text(json.dumps(out, indent=1) + "\n")
