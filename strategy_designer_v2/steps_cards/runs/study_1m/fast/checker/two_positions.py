"""The positions of v8's and v28's 42 strategies, bar by bar, from my own engine run (two_engine.py): the bot's 24 coins, joined prices, 2025-01 to 2026-08-31. One row only where the position changes.
  CACHE=DIR VENV_PYTHON -W ignore two_positions.py    -> two_positions.csv.gz, two_positions_strategies.csv
strategy = first 12 letters of the md5 of the research key (names in the second file). coin. t = END of the bar, UTC: the moment the order would leave. position = share of the strategy's own money on the coin after it, + bought, - sold short, BEFORE any weight or size.
A position drifts with the price between two rows; a row is written only where the strategy itself traded (more than 1e-6 beyond the drift). A window (4 months) starts from 0: the row that opens it is the engine's restart, flagged start = 1 where a position is there at its first bar. Those rows and the closings at a window's end are the engine's, not the strategy's.
Why this can't leak: finished bars to 2026-08-31, copied."""
import hashlib, json, os; from pathlib import Path
import pandas as pd
C = Path(os.environ["CACHE"]) / "two"; H = Path(__file__).resolve().parent; W2 = Path(os.environ["TWO"]); S = {}
for v in ("v8", "v28"):
    p = json.loads((W2 / f"pf_{v}.json").read_text())["strategies"]
    for s in p: S.setdefault(hashlib.md5(s["research"]["key"].encode()).hexdigest()[:12], {"key": s["research"]["key"], "bar": s["bar"], "v8 weight": 0., "v28 weight": 0.})[f"{v} weight"] = s["weight"]
R = []
for k, s in S.items():
    b = pd.read_pickle(C / f"{k}.pkl"); b["t"] = pd.to_datetime(b.timestamp).dt.tz_localize(None) + pd.Timedelta(s["bar"]); b = b.sort_values(["coin", "window", "t"]); q = b.groupby(["coin", "window"]); first = q.cumcount() == 0
    pos = b.position.fillna(0); drift = q.position.shift(1).fillna(0) * (1 + q.close.pct_change().fillna(0)) / (1 + q.value.pct_change().fillna(0)); m = (pos - drift).abs() > 1e-6
    x = b[m]; R.append(pd.DataFrame({"strategy": k, "coin": x.coin.str[:-3], "t": x.t.dt.strftime("%Y-%m-%d %H:%M"), "position": pos[m].round(5), "start": first[m].astype(int)}))
R = pd.concat(R); assert R.t.max() <= "2026-09-01 00:00"; assert set(R.coin).isdisjoint({"ICP", "CVX", "QNT", "MANA"}); R.to_csv(H / "two_positions.csv.gz", index=False, compression={"method": "gzip", "mtime": 0}); pd.DataFrame(S).T.rename_axis("strategy").to_csv(H / "two_positions_strategies.csv")
print(len(R), "rows", R.strategy.nunique(), "strategies", R.coin.nunique(), "coins", R.t.min(), R.t.max(), int(R.start.sum()), "window starts;", round((H / "two_positions.csv.gz").stat().st_size / 1e6, 1), "MB")
