"""What would a saving on BTC, ETH and XRP be worth to the whole bot?     VENV_PYTHON limits/live/worth.py [bps saved]     -> printed
Asked by the study session, 2026-12-24 15:02 Paris, written before the last reading. Share of those coins in the dollars the bot trades (../../bot_positions_from_2022.csv.gz, the replay without hindsight, to 2026-08-31) x the saving = bps on the average dollar the bot trades.
Why this can't leak: a sum over finished records of the past; no price and no gain is read."""
import sys; from pathlib import Path
import pandas as pd
x = pd.read_csv(Path(__file__).resolve().parents[2] / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "traded"]); x["day"] = pd.to_datetime(x.day); x = x[x.day < "2026-09-01"]; T = x.assign(k=x.coin.str.split("/").str[0].str.upper(), v=x.traded.abs())
S = lambda q: {c: round(100 * float(q.v[q.k == c].sum() / q.v.sum()), 1) for c in ("BTC", "ETH", "XRP")}; tot = lambda q: float(q.v[q.k.isin(["BTC", "ETH", "XRP"])].sum() / q.v.sum())
print("coins", sorted(T.k.unique())); print("share, of 100, by coin", S(T), "together", round(100 * tot(T), 1)); print("by year", {int(y): round(100 * tot(q), 1) for y, q in T.groupby(T.day.dt.year)})
for g in map(float, sys.argv[1:]): print(f"{g} bps saved there = {g * tot(T):.2f} bps on the bot's average dollar traded")
