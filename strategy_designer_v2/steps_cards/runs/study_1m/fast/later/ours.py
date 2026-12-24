"""Looks 1, 2, 8 on our 25 coins: each coin each year, the groups without their best and worst coin, month by month; what the bot earned on each.   VENV_PYTHON -W ignore later/ours.py   -> later/tables/ours.json
Why this can't leak: descriptions of days that are over (2022-01 to 2026-08, observation, BRIEFS.md rule 19); the bot's positions are its replay's, decided the day before."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent)]
import fast
OLD = ["BTC", "ETH", "LTC", "XRP", "BCH", "XMR", "ZEC"]; YS = (2022, 2023, 2024, 2025, 2026); out = {}
px = fast.panel("1d", observe=True); C = px["close"].ffill(); r = C.pct_change(fill_method=None)["2022":"2026-08-31"]; LAT = [c for c in C if c not in OLD]
eq = lambda q, cs: 100 * float((1 + q[cs].mean(axis=1)).prod() - 1)
Y = pd.DataFrame({y: {c: 100 * float((1 + r[c][str(y)].dropna()).prod() - 1) for c in C if r[c][str(y)].notna().sum() > 60} for y in YS}); Y["2025 on"] = [100 * float((1 + r[c]["2025":]).prod() - 1) for c in Y.index]
print("Each coin, % over the year\n", Y.loc[OLD + LAT].round(0).to_string()); out["each coin, %"] = json.loads(Y.round(1).to_json(orient="index"))
T = {}
for n, s in [(str(y), str(y)) for y in YS] + [("2025 on", slice("2025", None))]:
    q = r.loc[s]; e = Y[int(n) if n.isdigit() else n].dropna(); o, l = [c for c in OLD if c in e], [c for c in LAT if c in e]; bo, bl = e[o].idxmax(), e[l].idxmax()
    T[n] = {"old, equal parts each day": eq(q, o), "old, bought once": e[o].mean(), "old, middle coin": e[o].median(), f"old without its best": eq(q, [c for c in o if c != bo]), "old's best": bo, "old without ZEC and XMR": eq(q, [c for c in o if c not in ("ZEC", "XMR")]), "later, equal parts each day": eq(q, l), "later, bought once": e[l].mean(), "later, middle coin": e[l].median(), "later without its best": eq(q, [c for c in l if c != bl]), "later's best": bl, "BTC": e["BTC"], "later coins above BTC, of": f"{int((e[l] > e['BTC']).sum())} of {len(l)}", "old coins above BTC, of 6": int((e[o] > e["BTC"]).sum())}
T = pd.DataFrame(T); print(T.map(lambda x: round(x, 0) if isinstance(x, float) else x).to_string()); out["groups"] = json.loads(T.map(lambda x: round(x, 1) if isinstance(x, float) else x).to_json())
# the bot
b = pd.read_csv(HERE.parent / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); b["y"] = b.day.dt.year; b["g"] = np.where(b.coin.isin(OLD), "old", "later"); b["net"] = b.gross - b.traded * 9.5e-4 * .82; assert b.day.max() <= pd.Timestamp("2026-08-31")
def bps(x): return 1e4 * x.gross.sum() / x.traded.sum()
c = b.groupby(["coin", "y"]).apply(bps).unstack().round(0); c["points 2025 on"] = (100 * b[b.y >= 2025].groupby("coin").gross.sum() / 25).round(1); print("Bot, bps a dollar traded before costs\n", c.loc[[x for x in OLD + LAT if x in c.index]].to_string()); out["bot, bps a dollar by coin"] = json.loads(c.to_json(orient="index"))
G = {}
for n, m in {"old": b.g == "old", "old without ZEC and XMR": (b.g == "old") & ~b.coin.isin(["ZEC", "XMR"]), "ZEC and XMR": b.coin.isin(["ZEC", "XMR"]), "later": b.g == "later"}.items(): G[n] = {**{str(y): round(bps(b[m & (b.y == y)]), 1) for y in YS}, "2025 on": round(bps(b[m & (b.y >= 2025)]), 1)}
for bar in ("1d", "4h", "1h"): G[f"later, {bar}"] = {str(y): round(bps(b[(b.g == "later") & (b.bar == bar) & (b.y == y)]), 1) for y in YS}
print(pd.DataFrame(G).T.to_string()); out["bot, bps a dollar by group"] = G
(HERE / "tables/ours.json").write_text(json.dumps(out, indent=1) + "\n")
