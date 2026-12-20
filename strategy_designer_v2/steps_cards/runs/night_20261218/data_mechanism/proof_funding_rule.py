"""The proof of the funding feed's rule change, D2/D5 (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md; card:
common/extra_series.md). A rerun on fixed inputs, compared value by value.

  VENV_PYTHON -I .../proof_funding_rule.py snapshot NAME     (writes NAME.csv.gz in the scratch folder given by $OUT)
  VENV_PYTHON -I .../proof_funding_rule.py compare BEFORE AFTER   (writes proof_funding_rule.json beside this file)

snapshot: for the 19 portfolio coins of the live list (no final coin) and the bars 1h and 1d, the funding value every
bar of the coin's price file receives (DataManager's pre-merge, the value the replay hands each bar), over the whole
funding file (2020 to 2026-12-16), through the engine's own registration (mechanism_checks.view's registration,
without the replay: the same values, faster).
compare: per coin and bar, bars equal, bars changed (and of those: became empty, value changed), split by the part of
the file (Kraken's own rows from 2025-12-10, the stand-in before).

Why this cannot leak: it reads stored files and runs no strategy.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
sys.path.insert(0, str(BOT))
LOCAL = BOT / "local_data"
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD"}
COINS = [c for c in json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"] if c not in FINAL]
OUT = Path(os.environ.get("OUT", "/tmp"))
OWN_FROM = pd.Timestamp("2025-12-10")

import logging  # noqa: E402
logging.disable(logging.WARNING)


def values(coin, bar_s):
    from data.data_manager import DataManager
    from data.feed_registry import FEED_AGG, FEED_DELAY_SECONDS, FEED_FILL, FEED_REGISTRY, FEED_WINDOW_SECONDS
    f0 = pd.read_csv(LOCAL / f"krakenfutures_{coin}_funding_1h.csv", usecols=["timestamp"], parse_dates=["timestamp"])
    bar = {3600: "1h", 86400: "1d"}[bar_s]
    p0 = pd.read_csv(LOCAL / f"kraken_{coin}_{bar}.csv", usecols=["timestamp"], parse_dates=["timestamp"])
    start = str((max(f0.timestamp.min(), p0.timestamp.min()) + pd.Timedelta(days=1)).date())
    end = "2026-11-17"          # inside every portfolio coin's price coverage (1d and 1h)
    dm = DataManager([coin], interval_seconds=bar_s, mode="backtest")
    price = dm.fetch_historical_data(coin, start, end, exchange="kraken")
    f = FEED_REGISTRY["funding_rate"]([coin], start, end, data_dir=str(LOCAL), exchange="kraken")
    f.remote, f.localStorage = False, True
    dm.register_feed("funding_rate", f, window_seconds=FEED_WINDOW_SECONDS["funding_rate"],
                     agg=FEED_AGG["funding_rate"], fill=FEED_FILL["funding_rate"],
                     delay_seconds=FEED_DELAY_SECONDS["funding_rate"], required=True)
    enriched = dm._premerge_aux_feeds(coin, price)
    return enriched[["timestamp", "funding_rate"]].assign(coin=coin, bar=bar_s)


def snapshot(name):
    frames = [values(c, b) for c in COINS for b in (3600, 86400)]
    pd.concat(frames).to_csv(OUT / f"{name}.csv.gz", index=False, float_format="%.17g")
    print("wrote", OUT / f"{name}.csv.gz", sum(len(x) for x in frames), "rows")


def compare(before, after):
    a = pd.read_csv(OUT / f"{before}.csv.gz", parse_dates=["timestamp"])
    b = pd.read_csv(OUT / f"{after}.csv.gz", parse_dates=["timestamp"])
    m = a.merge(b, on=["coin", "bar", "timestamp"], suffixes=("_before", "_after"), how="outer", indicator=True)
    x, y = m["funding_rate_before"], m["funding_rate_after"]
    same = (x == y) | (x.isna() & y.isna())
    m["state"] = np.where(same, "equal", np.where(y.isna(), "became empty", np.where(x.isna(), "became a value",
                                                                                     "value changed")))
    m["part"] = np.where(m.timestamp >= OWN_FROM, "kraken_own", "stand_in")
    out = {"rows_only_in_one": int((m["_merge"] != "both").sum())}
    for bar, g in m.groupby("bar"):
        key = {3600: "1h", 86400: "1d"}[bar]
        out[key] = {part: gg["state"].value_counts().to_dict() for part, gg in g.groupby("part")}
        ch = g[g.state == "value changed"]
        if len(ch):
            rel = ((ch.funding_rate_after - ch.funding_rate_before).abs() / ch.funding_rate_before.abs().clip(lower=1e-12))
            out[key]["value_changed_median_rel"] = float(rel.median())
            out[key]["value_changed_sample"] = ch.head(5)[["coin", "timestamp", "funding_rate_before",
                                                         "funding_rate_after"]].astype(str).values.tolist()
        em = g[g.state == "became empty"]
        out[key]["became_empty_sample"] = em.head(5)[["coin", "timestamp", "funding_rate_before"]].astype(str).values.tolist()
    (HERE / "proof_funding_rule.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "snapshot":
        snapshot(sys.argv[2])
    else:
        compare(sys.argv[2], sys.argv[3])
