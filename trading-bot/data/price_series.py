"""Which price series a run reads (topic 09 of the cards, 2026-12-22): one setting for the traded coin's bars, the
other coins' bars and the trade count.

  spot    (the default)  Kraken spot's bars: local_data/kraken_<COIN>USD_<bar>.csv.
  joined                 the same files' names in local_data/joined/: the price is spot's until the day before the
                         coin's first full day of unbroken history on Kraken Futures, and Futures' from that day (the
                         market the bot trades); the volume and the trade count are Kraken spot's throughout. Written by
                         tools/join_kraken_prices.py, with a coverage.yaml of its own.

The setting is the environment variable PRICE_SERIES, so that every process a run starts reads the same series; a
backtest protocol names it in its field `price_series` (backtest/run_protocol.py sets the variable from it and writes it
in the run's summary). The other feeds (funding, open interest, macro ...) are read from local_data/ in both.

Why this can't leak: it only chooses a folder; every bar of either holds its own hours only.
"""
import os
from pathlib import Path

SPOT, JOINED = "spot", "joined"
SETTING = "PRICE_SERIES"


def name() -> str:
    """The series this process reads."""
    value = os.environ.get(SETTING) or SPOT
    if value not in (SPOT, JOINED):
        raise ValueError(f"{SETTING}={value!r}: the price series is {SPOT!r} or {JOINED!r}")
    return value


def use(series) -> str:
    """Set the series for this process and those it starts (None: spot). Returns its name."""
    os.environ[SETTING] = series or SPOT
    return name()


def folder(data_dir):
    """The folder of the price files: `data_dir` as given for spot, its subfolder `joined` for the joined series."""
    return data_dir if name() == SPOT else type(data_dir)(os.path.join(data_dir, JOINED))
