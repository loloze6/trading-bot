"""Stage (d), each series' history on the 24 live coins (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md): from the
stored files, per coin, the first and last date, the source of each part (coverage.yaml), the holes. Dates and counts
only (for the five final coins no value is read).

  VENV_PYTHON -I .../series_history.py      -> series_history.json

Why this cannot leak: it reads stored files' stamps and counts; no decision reads it.
"""
import json
import sys
from pathlib import Path

import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
BOT = HERE.parents[4] / "trading-bot"
LOCAL = BOT / "local_data"
COINS = json.loads((BOT / "portfolios/v8_24coins/portfolio.json").read_text())["coins"]
COV = yaml.safe_load((LOCAL / "coverage.yaml").read_text())["files"]


def holes(stamps, step):
    """Missing steps between the first and last stamp, and the longest run of missing steps."""
    s = pd.Series(sorted(stamps.unique()))
    d = s.diff().dropna()
    gaps = d[d > step]
    missing = int(((gaps / step) - 1).sum()) if len(gaps) else 0
    longest = int((gaps.max() / step) - 1) if len(gaps) else 0
    return missing, longest, len(gaps)


def funding(coin):
    p = LOCAL / f"krakenfutures_{coin}_funding_1h.csv"
    if not p.exists():
        return {"file": None}
    df = pd.read_csv(p, usecols=["timestamp", "funding_rate"], parse_dates=["timestamp"]).dropna()
    cov = COV.get(p.name, [])
    own = [e for e in cov if "stand-in" not in (e.get("source") or "")]
    own_start = min(pd.Timestamp(e["start"]) for e in own) if own else None
    out = {"first": str(df.timestamp.min()), "last": str(df.timestamp.max()), "rows": len(df),
           "kraken_own_from": str(own_start.date()) if own_start is not None else None,
           "stand_in": [e["source"].split(",")[0] for e in cov if "stand-in" in (e.get("source") or "")],
           "poor_stand_in": any("POOR" in (e.get("source") or "").upper() for e in cov)}
    if own_start is not None:
        k = df[df.timestamp >= own_start]
        out["kraken_own_missing_hours"], out["kraken_own_longest_hole_h"], _ = holes(k.timestamp, pd.Timedelta(hours=1))
        b = df[df.timestamp < own_start]
    else:
        b = df
    if len(b):
        out["stand_in_missing_8h"], out["stand_in_longest_hole_8h"], _ = holes(b.timestamp, pd.Timedelta(hours=8))
    return out


def trade_count(coin):
    out = {}
    for bar, step in (("1d", pd.Timedelta(days=1)), ("1h", pd.Timedelta(hours=1))):
        p = LOCAL / f"kraken_{coin}_{bar}.csv"
        if not p.exists():
            out[bar] = None
            continue
        df = pd.read_csv(p, usecols=["timestamp", "number_of_trades"], parse_dates=["timestamp"])
        has = df["number_of_trades"].notna()
        out[bar] = {"first": str(df.timestamp.min().date()), "last": str(df.timestamp.max().date()), "rows": len(df),
                    "rows_without_count": int((~has).sum()), "rows_count_0": int((df["number_of_trades"] == 0).sum()),
                    "missing_bars": holes(df.timestamp, step)[0]}
    return out


def main():
    out = {"coins": COINS, "funding": {c: funding(c) for c in COINS},
           "trade_count": {c: trade_count(c) for c in COINS}}
    (HERE / "series_history.json").write_text(json.dumps(out, indent=1))
    print("coin | funding first | Kraken own from | stand-in poor | own missing h | 1d count from | 1d no count | "
          "1h count from | 1h to | 1h no count | 1h missing bars")
    for c in COINS:
        f, t = out["funding"][c], out["trade_count"][c]
        d, h = t.get("1d") or {}, t.get("1h") or {}
        print(c, "|", f.get("first", "")[:10], "|", f.get("kraken_own_from"), "|", f.get("poor_stand_in"), "|",
              f.get("kraken_own_missing_hours"), "|", d.get("first"), "|", d.get("rows_without_count"), "|",
              h.get("first"), "|", h.get("last"), "|", h.get("rows_without_count"), "|", h.get("missing_bars"))


if __name__ == "__main__":
    main()
