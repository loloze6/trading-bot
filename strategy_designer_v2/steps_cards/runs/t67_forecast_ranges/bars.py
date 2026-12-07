"""T67 (topic 67): one book's bars, as the analyses of this folder read them.

For a book of the register (orchestration/ideas_similarities_check/register/books.json), from its common record
(04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz) and its config's sizing block:

  coin, window, ts, day, year, close, f (the forecast at the bar's close), pos (the position held after the bar's
  close), ret (the book's return over the bar, from the record's value), cr (the coin's return over the bar),
  vf (the position volatility factor at the bar's close, rebuilt: target / the coin's yearly volatility over the
  sizing window, as strategies/registry.py computes it), e (the effective forecast of the position held:
  10 x pos / vf, the forecast the position corresponds to; it differs from f when the holding rule keeps a bet).

Rows: one per coin and bar, the first window kept when windows overlap (as orchestration/combine does per day).
Why this cannot leak: an analysis after the fact on finished records; vf reads only closes at or before the bar.
"""
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
DATA = STEPS.parents[1] / "trading-bot" / "local_data"
REG = STEPS / "orchestration" / "ideas_similarities_check" / "register"
PORT = STEPS / "orchestration" / "combine" / "portfolios"
CACHE = Path("/tmp/t67_cache")


@lru_cache(maxsize=None)
def register():
    return {r["key"]: r for r in json.loads((REG / "books.json").read_text())}


def record(row):
    return STEPS / "04_backtest" / row["run"] / "common" / "backtests" / row["id"]


@lru_cache(maxsize=None)
def closes(coin, bar):
    d = pd.read_csv(DATA / f"kraken_{coin}_{bar}.csv", usecols=["timestamp", "close"])
    d["ts"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
    return d.drop_duplicates("ts").set_index("ts").close.sort_index()


def vol_factor(coin, bar, sizing):
    c = closes(coin, bar)
    r = c.pct_change()
    vol = r.rolling(sizing["window"]).std(ddof=1) * np.sqrt(sizing["periods_per_year"])
    return sizing["target_annual_vol"] / vol


def book_bars(key):
    CACHE.mkdir(exist_ok=True)
    row = register()[key]
    f = CACHE / (row["run"] + "__" + row["id"] + ".pkl")
    if f.exists():
        return pd.read_pickle(f)
    rec = record(row)
    b = pd.read_csv(rec / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "forecast", "position", "value"])
    b["ts"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
    b = b.sort_values(["coin", "window", "ts"])
    g = b.groupby(["coin", "window"])
    b["ret"] = g.value.pct_change()
    b["cr"] = g.close.pct_change()
    b = b.dropna(subset=["ret"])
    b = b.drop_duplicates(["coin", "ts"], keep="first")
    cfg = json.loads((rec / "config.json").read_text())
    sizing = cfg.get("strategies", {}).get("sizing") or cfg.get("sizing")
    parts = []
    for coin, x in b.groupby("coin"):
        if sizing:
            x = x.assign(vf=vol_factor(coin, row["bar"], sizing).reindex(x.ts).to_numpy())
        else:
            x = x.assign(vf=np.nan)
        parts.append(x)
    b = pd.concat(parts)
    b = b.rename(columns={"forecast": "f", "position": "pos"})
    b["e"] = 10 * b.pos / b.vf
    b["day"] = b.ts.dt.normalize()
    b["year"] = b.ts.dt.year
    out = b[["coin", "window", "ts", "day", "year", "close", "f", "pos", "ret", "cr", "vf", "e"]].reset_index(drop=True)
    out.to_pickle(f)
    return out


def with_previous(b):
    """Each bar with the forecast, position and effective forecast held over it (those of the previous close)."""
    b = b.sort_values(["coin", "window", "ts"]).copy()
    g = b.groupby(["coin", "window"])
    for c in ("f", "pos", "e", "vf"):
        b[c + "0"] = g[c].shift(1)
    return b.dropna(subset=["pos0"])


def books(version):
    p = json.loads((PORT / version / "portfolio.json").read_text())
    return {b["key"]: b["weight"] for b in p["books"]}
