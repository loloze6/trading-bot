"""Write the price history a portfolio on the joined prices warms up on (live/candles.py), in its own folder:
history/<COIN>.csv.gz, the last rows of the joined file (local_data/joined/kraken_<COIN>_1h.csv), as many as the
longest warm-up among its strategies needs.

    python live/tools/warm_up_history.py portfolios/<name>

Why a file: the host holds none of the research's data, and Kraken's public spot candles, the volume's source, reach 30
days back only. The bot adds the hours since its end, so a run starts within 30 days of it; a restart continues from
the hours the run itself recorded. Later: bring the prices up to date (local_data/README.md, 3.2b), then write it again.
Why this can't leak: past hours of the backtest's own file, copied.
"""
import argparse
import gzip
import sys
from pathlib import Path

import pandas as pd

BOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOT))
from live import candles, kraken, portfolio as pf  # noqa: E402


def write(folder, data=BOT / "local_data" / "joined"):
    """The files' names and rows, and the last day a run can start on: {coin: rows}, date."""
    from live.portfolio_run import warmup_start
    from strategies.main_strategy import AdvancedStrategy
    folder = Path(folder)
    p = pf.load(folder / "portfolio.json")
    if p.price_series is None:
        raise SystemExit(f"{folder}: no price_series in its portfolio.json, its history comes from the exchange")
    need = [(AdvancedStrategy(config_path=str(s.config)).required_bars, s.interval) for s in p.strategies]
    out = folder / candles.HISTORY
    out.mkdir(exist_ok=True)
    rows, ends = {}, []
    for c in p.coins:
        d = pd.read_csv(data / f"kraken_{c}_1h.csv", usecols=kraken.COLUMNS, dtype=str)[kraken.COLUMNS]
        end = pd.Timestamp(d["timestamp"].iloc[-1]) + candles.HOUR
        d = d[d["timestamp"] >= min(warmup_start(end, bars, interval) for bars, interval in need)]
        # mtime 0: the same rows give the same file
        with open(out / f"{c}.csv.gz", "wb") as f, gzip.GzipFile(fileobj=f, mode="wb", filename="", mtime=0) as z:
            z.write(d.to_csv(index=False, lineterminator="\n").encode())
        rows[c] = len(d)
        ends.append(end)
    return rows, min(ends) + candles.SPOT_REACH


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("folder")
    done, until = write(a.parse_args().folder)
    print(f"{len(done)} coins, {min(done.values())} to {max(done.values())} hours each; a run can start until {until} UTC")
