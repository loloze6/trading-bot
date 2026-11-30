"""REGIME_CONTRACT proof: a record's regime columns against the rule, bar by bar. For each bar of each coin and window:
the record's regime_trend and regime_agitation against regime.coin_regime called directly on the coin's daily price
file (all its history); and, for a regime named, the bars where the strategy holds a position
(postRebalance_current_allocation not 0) and the bars where its forecast is not 0, inside that regime. Daily records.

  python3 check_columns.py RECORD [--regime "falling agitated"]
"""
import argparse, sys
from pathlib import Path

import pandas as pd

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
import regime as R  # noqa: E402
from coins import DATA  # noqa: E402


def main():
    a = argparse.ArgumentParser()
    a.add_argument("record", type=Path)
    a.add_argument("--regime")
    args = a.parse_args()
    n = diff = held = held_in = active = active_in = 0
    for coin in sorted(p for p in args.record.iterdir() if p.is_dir()):
        files = sorted(coin.glob("w*/bars.csv.gz"))
        if not files:
            continue
        px = pd.read_csv(DATA / f"kraken_{coin.name}_1d.csv", usecols=["timestamp", "close"])
        px["day"] = pd.to_datetime(px.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        st = R.coin_regime(px.drop_duplicates("day").set_index("day").close)
        for f in files:
            b = pd.read_csv(f, usecols=["timestamp", "forecast", "postRebalance_current_allocation", "regime_trend", "regime_agitation"])
            day = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
            want = st.reindex(day.to_numpy()).fillna(R.UNKNOWN)
            bad = (b.regime_trend.to_numpy() != want.trend.to_numpy()) | (b.regime_agitation.to_numpy() != want.agitation.to_numpy())
            n += len(b); diff += int(bad.sum())
            if args.regime:
                inside = R.in_regime(b, args.regime).to_numpy()
                h = b.postRebalance_current_allocation.fillna(0).to_numpy() != 0
                on = b.forecast.fillna(0).to_numpy() != 0
                held += int(h.sum()); held_in += int((h & inside).sum())
                active += int(on.sum()); active_in += int((on & inside).sum())
    print(f"bars: {n}; columns differing from coin_regime: {diff}")
    if args.regime:
        print(f"bars in a position: {held}, inside {args.regime}: {held_in}; bars with a forecast: {active}, inside: {active_in}")


if __name__ == "__main__":
    main()
