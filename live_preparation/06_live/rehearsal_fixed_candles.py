"""The stage 5 rehearsal on fixed candles: v8_24coins, mock, the 98 days before 2026-12-08, 538 USD; Kraken's fetch
replaced by the candles of one earlier fetch (CANDLES_DIR), so two runs read the same input."""
import sys, os, time
from pathlib import Path
import pandas as pd
BOT = Path(sys.argv[1]); out = Path(sys.argv[2]); workers = int(sys.argv[3]); cdir = Path(sys.argv[4])
sys.path.insert(0, str(BOT)); os.chdir(BOT)
from live import kraken, portfolio as pf
from live.portfolio_run import run_mock_mode
p = pf.load("portfolios/v8_24coins/portfolio.json")
ex = kraken.make_exchange("real", with_keys=False)
steps = kraken.instrument_steps(p.coins, ex)
data = {}
for c in p.coins:
    d = pd.read_csv(cdir / f"{c}.csv", parse_dates=["timestamp"])
    d["ms"] = d["timestamp"].astype("int64") // 1_000_000
    data[kraken.ccxt_symbol(c)] = d
def fetch_ohlcv(symbol, timeframe, since=None, limit=2000, params=None):
    d = data[symbol]
    rows = d[d["ms"] >= since - since % 3_600_000].head(limit)
    return rows[["ms", "open", "high", "low", "close", "volume"]].values.tolist()
ex.fetch_ohlcv = fetch_ohlcv
t = time.time()
run_mock_mode("portfolios/v8_24coins/portfolio.json", "rehearsal", 98, 538.0, steps, ex, now="2026-12-08 00:30:00", root=out, workers=workers)
print("done", round(time.time() - t), "s")
