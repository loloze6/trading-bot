"""How alike are the Binance spot buy share (series 2's feeds) and the venue perpetual's own buy share (series 3's), coin
by coin, on the days both exist (record: runs/NIGHT_20261217_DATA_MAP_RUN.md).

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/taker_overlap.py

Per day: Binance's taker_buy_volume / taker_total_volume, against Kraken Futures' perp_buy_volume / (buy + sell), both
minus one half. Per coin: days, the correlation of the two daily shares, the share of days they lean the same way,
and the same on 7-day sums. The portfolio coins only (no final coin). Writes taker_overlap.json beside this script.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
FINAL = {"XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB"}


def main():
    rows = []
    for f in sorted(LOCAL.glob("krakenfutures_*_analytics_1d.csv")):
        coin = f.name.split("_")[1][:-3]
        b = LOCAL / f"binance_{coin}USDT_taker_1d.csv"
        if coin in FINAL or not b.exists():
            continue
        k = pd.read_csv(f, parse_dates=["timestamp"]).set_index("timestamp")
        s = pd.read_csv(b, parse_dates=["timestamp"]).set_index("timestamp")
        j = k.join(s, how="inner").dropna(subset=["perp_buy_volume", "perp_sell_volume", "taker_buy_volume", "taker_total_volume"])
        j = j[(j.perp_buy_volume + j.perp_sell_volume > 0) & (j.taker_total_volume > 0)]
        if len(j) < 60:
            continue
        kr = j.perp_buy_volume / (j.perp_buy_volume + j.perp_sell_volume) - 0.5
        bn = j.taker_buy_volume / j.taker_total_volume - 0.5
        w = j.resample("7D").sum()
        w = w[(w.perp_buy_volume + w.perp_sell_volume > 0) & (w.taker_total_volume > 0)]
        kw = w.perp_buy_volume / (w.perp_buy_volume + w.perp_sell_volume) - 0.5
        bw = w.taker_buy_volume / w.taker_total_volume - 0.5
        rows.append({"coin": coin, "days": len(j), "from": str(j.index.min().date()),
                     "correlation": round(float(kr.corr(bn)), 3),
                     "same_lean": round(float((np.sign(kr) == np.sign(bn)).mean()), 3),
                     "weekly_correlation": round(float(kw.corr(bw)), 3)})
    out = {"coins": rows}
    (HERE / "taker_overlap.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))
    x = pd.DataFrame(rows)
    print("median correlation", x.correlation.median(), "median same lean", x.same_lean.median(), "median weekly", x.weekly_correlation.median())


if __name__ == "__main__":
    main()
