"""Is Binance's price a close stand-in for Kraken's, for the months before Kraken listed a coin? (session D, night
2026-12-18; record: runs/NIGHT_20261218_DATA_SOURCES_RUN.md, 2h.) Binance's USDT pairs start 5 to 21 months before
Kraken's USD pairs on 10 of our coins; price is tied across venues by arbitrage (the rule), so it should carry; this
measures how closely, on the years both exist.

  VENV_PYTHON -I .../price_stand_in.py CACHE_DIR

Kraken: trading-bot/local_data/kraken_<COIN>USD_1d.csv (the bot's own daily bars, close).
Binance: https://data.binance.vision/data/spot/monthly/klines/<COIN>USDT/1d/<COIN>USDT-1d-YYYY-MM.zip (no key; close
in USDT, not converted: the USDT/USD gap is part of what is measured).
Per coin, on the days both exist from Kraken's first day to 2026-11-30: the median and the 95th percentile of the
absolute gap between the two closes, the correlation of daily returns, and the share of days whose returns have
the same sign. The non-final coins that gain history only (TRX, NEAR, AVAX, INJ, ALGO, ADA, DOGE; SOL, LINK, SHIB
are final, never read). Rule fixed before computing: a close stand-in when the median gap is below 0.5 % and the
return correlation above 0.95.
Why this cannot leak: it compares two histories after the fact; no decision reads it.
Writes price_stand_in.json beside this script.
"""
import io, json, sys, time, urllib.error, urllib.request, zipfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
LOCAL = REPO / "trading-bot/local_data"
COINS = ["TRX", "NEAR", "AVAX", "INJ", "ALGO", "ADA", "DOGE"]


def binance(coin, first, cache):
    rows = []
    for m in pd.period_range(first, "2026-11", freq="M").astype(str):
        f = cache / f"bs_{coin}_{m}.zip"
        if not f.exists():
            u = f"https://data.binance.vision/data/spot/monthly/klines/{coin}USDT/1d/{coin}USDT-1d-{m}.zip"
            try:
                f.write_bytes(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())
            except urllib.error.HTTPError:
                continue
            time.sleep(0.1)
        with zipfile.ZipFile(f) as z:
            for line in z.read(z.namelist()[0]).decode().splitlines():
                p = line.split(",")
                if p[0].isdigit():
                    t = int(p[0])
                    rows.append((t // 1000 if t > 1e14 else t, float(p[4])))
    d = pd.DataFrame(rows, columns=["ms", "close"]).drop_duplicates("ms")
    return pd.Series(d["close"].values, index=pd.to_datetime(d["ms"], unit="ms").dt.normalize()).sort_index()


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for coin in COINS:
        k = pd.read_csv(LOCAL / f"kraken_{coin}USD_1d.csv", usecols=["timestamp", "close"])
        k = pd.Series(k["close"].values, index=pd.to_datetime(k["timestamp"]).dt.normalize())
        k = k[k.index < "2026-12-01"]
        b = binance(coin, k.index.min().strftime("%Y-%m"), cache)
        j = pd.concat([k.rename("kraken"), b.rename("binance")], axis=1, sort=True).dropna()
        gap = (j["binance"] / j["kraken"] - 1).abs()
        r = np.log(j).diff().dropna()
        corr = float(r["kraken"].corr(r["binance"]))
        rows.append({"coin": coin, "days": len(j), "from": str(j.index.min().date()), "median_gap_pct": round(100 * float(gap.median()), 3),
                     "p95_gap_pct": round(100 * float(gap.quantile(0.95)), 3), "return_correlation": round(corr, 4),
                     "same_sign": round(float((np.sign(r["kraken"]) == np.sign(r["binance"])).mean()), 3),
                     "close_stand_in": bool(gap.median() < 0.005 and corr > 0.95)})
    out = {"rule": "close stand-in: median gap < 0.5 % and daily return correlation > 0.95", "coins": rows}
    (HERE / "price_stand_in.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
