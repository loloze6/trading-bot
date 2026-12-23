"""The candles a live run decides on (mock, paper, live), one shape for its start and for each hour
(live_preparation/02_market_data.md, "The price series"). Two sources; the portfolio's field `price_series` chooses:

  Futures   (the field absent)          Kraken Futures' completed hourly candles, price and volume, as before.
  Joined    (`"price_series": "joined"`) the backtest's joined series (data/price_series.py): Kraken Futures' price with
            Kraken spot's volume, an hour nobody traded on spot having a volume of 0. At the start, the history comes
            from, in this order, each one only after the end of the one before:
              1. the portfolio's folder: history/<COIN>.csv.gz, the joined file's rows (live/tools/warm_up_history.py);
              2. the run's earlier sessions: candles/<COIN>.csv, what the bot itself recorded;
              3. the exchange. Kraken's public spot candles reach 720 hours back: a longer gap is refused, never filled.

An hour is given once both its price and its volume are there: spot late or not answering, the coin's hour waits, as a
late Futures candle does, and is decided at the next cycle that has it.

Why this can't leak: only hours that have wholly passed on the clock given, on both markets (kraken.
fetch_completed_candles); the stored history is past hours; nothing is rescaled or estimated.
"""
from __future__ import annotations

import datetime
import logging
from pathlib import Path

import pandas as pd

from live import kraken

HOUR = datetime.timedelta(hours=1)
SPOT_REACH = datetime.timedelta(hours=720)      # what Kraken's public spot candles give, whatever is asked
HISTORY = "history"                             # the portfolio folder's subfolder
logger = logging.getLogger("trading_bot")


class HistoryMissing(RuntimeError):
    """The joined series cannot be built up to now for a coin: the run is refused, the reason and the remedy said."""


class Futures:
    """Kraken Futures' own candles, price and volume."""

    def __init__(self, exchange):
        self.ex = exchange

    def history(self, coin, first_day, now):
        return kraken.fetch_completed_candles(self.ex, coin, 3600, first_day, now)

    new = history


class Joined:
    """Kraken Futures' price with Kraken spot's volume. `folder`: the portfolio's; `sessions`: the run's earlier
    session folders, in time order."""

    def __init__(self, exchange, spot, folder, sessions=()):
        self.ex, self.spot, self.folder, self.sessions = exchange, spot, Path(folder), list(sessions)

    def history(self, coin, first_day, now):
        path = self.folder / HISTORY / f"{coin}.csv.gz"
        if not path.exists():
            raise HistoryMissing(f"{coin}: no {HISTORY}/{path.name} in the portfolio's folder "
                                 "(live/tools/warm_up_history.py writes it)")
        rows = pd.read_csv(path, parse_dates=["timestamp"])[kraken.COLUMNS]
        for s in self.sessions:
            f = Path(s) / "candles" / f"{coin}.csv"
            if f.exists():
                own = pd.read_csv(f)
                own["timestamp"] = pd.to_datetime(own["timestamp"], errors="coerce")
                own = own.dropna().iloc[:-1]            # the last line may be cut (a crash as it was written): asked again
                own = own[own["timestamp"] > rows["timestamp"].iloc[-1]]
                rows = pd.concat([rows, own], ignore_index=True) if len(own) else rows
        fresh = self._join(coin, rows["timestamp"].iloc[-1] + HOUR, now)
        rows = pd.concat([rows, fresh], ignore_index=True) if len(fresh) else rows
        if rows["timestamp"].iloc[0] > pd.Timestamp(first_day):          # said, not refused: a strategy not ready refuses the start itself
            logger.warning(f"{coin}: its history begins at {rows['timestamp'].iloc[0]}, after the {first_day} asked "
                           "(longer files: live/tools/warm_up_history.py)")
        return rows[(rows["timestamp"] >= first_day) & (rows["timestamp"] + HOUR <= now)].reset_index(drop=True)

    def new(self, coin, since, now):
        """The hours since the last one fed; a market that does not answer: said, no hour given yet."""
        try:
            return self._join(coin, since, now)
        except HistoryMissing:
            raise
        except Exception as e:
            logger.warning(f"{coin}: no hour given, the candles did not come ({type(e).__name__}: {e})")
            return pd.DataFrame({c: pd.Series(dtype="datetime64[ns]" if c == "timestamp" else float) for c in kraken.COLUMNS})

    def _join(self, coin, since, now):
        if since < now.floor("h") - SPOT_REACH:
            raise HistoryMissing(f"{coin}: its history ends at {since}, more than {SPOT_REACH.days} days ago, further than "
                                 "Kraken's spot candles reach (write it again: live/tools/warm_up_history.py)")
        price = kraken.fetch_completed_candles(self.ex, coin, 3600, since, now)
        if price.empty:
            return price
        volume = kraken.fetch_spot_volume(self.spot, coin, since, now)
        if volume.empty:
            return price.iloc[:0]
        price = price[price["timestamp"] <= volume.index[-1]].reset_index(drop=True)      # the later ones wait
        price["volume"] = price["timestamp"].map(volume).fillna(0.0).astype(float)
        return price


def source(portfolio, exchange, spot, folder, sessions=()):
    """The candles of a run on `portfolio` (live/portfolio.py); `spot`: a client of Kraken's spot market."""
    if portfolio.price_series is None:
        return Futures(exchange)
    return Joined(exchange, spot or kraken.make_spot(), folder, sessions)
