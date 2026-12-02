"""Fetch the public funding-rate history of the 25 portfolio coins (card: ../01_funding_check.md, "Data").

  VENV_PYTHON -I live_preparation/funding/fetch.py

Two public sources, no keys:
- Kraken Futures (the venue the bot targets): `derivatives/api/v4/historicalfundingrates`, one rate per hour, per
  perpetual `PF_<coin>USD` (BTC is XBT). The API returns only its last ~12 months.
- Binance USD-M perpetuals, its public archive `data.binance.vision` (monthly files, one rate per 8 hours, from each
  contract's listing, 2019-09 at the earliest). Binance's API and Bybit's refuse this machine's location (451 / 403);
  the archive does not. The longest and broadest public history of the coins we found.
Writes `data/kraken/<coin>.csv.gz` (time_utc, rate: the hourly relativeFundingRate) and `data/binance/<coin>.csv.gz`
(time_utc, rate: the 8-hour rate). A coin a source does not list is logged and skipped.
Why this cannot leak: the check reads funding after the fact, to price a finished portfolio; nothing it fetches feeds a
decision of any strategy.
"""
import io, json, re, time, urllib.request, urllib.error, zipfile
from pathlib import Path
import pandas as pd

OUT = Path(__file__).resolve().parent / "data"
COINS = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
         "LTC", "NEAR", "ONDO", "PEPE", "SUI", "TAO", "TRX", "XMR", "XRP", "ZEC"]   # v8's portfolio coins (measures.json)
KRAKEN = {c: f"PF_{'XBT' if c == 'BTC' else c}USD" for c in COINS}
BINANCE = {c: f"{'1000PEPE' if c == 'PEPE' else c}USDT" for c in COINS}            # PEPE trades per 1000 coins: same rate
ARCHIVE = "https://data.binance.vision"
LISTING = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?prefix=data/futures/um/monthly/fundingRate/{s}/"


def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:  # network: retry with backoff
            err = e
        time.sleep(2 ** i)
    raise err


def kraken(coin):
    d = json.loads(get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={KRAKEN[coin]}"))
    r = pd.DataFrame(d.get("rates", []))
    if r.empty:
        return None
    return pd.DataFrame({"time_utc": r.timestamp, "rate": r.relativeFundingRate})


def binance(coin):
    keys = re.findall(r"<Key>([^<]+\.zip)</Key>", get(LISTING.format(s=BINANCE[coin])).decode())
    parts = []
    for k in sorted(keys):
        z = zipfile.ZipFile(io.BytesIO(get(f"{ARCHIVE}/{k}")))
        x = pd.read_csv(z.open(z.namelist()[0]))
        if "calc_time" not in x.columns:          # the oldest files carry no header
            x = pd.read_csv(z.open(z.namelist()[0]), header=None, names=["calc_time", "funding_interval_hours", "last_funding_rate"])
        parts.append(x)
    if not parts:
        return None
    x = pd.concat(parts, ignore_index=True)
    t = pd.to_datetime(x.calc_time, unit="ms", utc=True).dt.round("min")
    return pd.DataFrame({"time_utc": t.dt.strftime("%Y-%m-%dT%H:%M:%SZ"), "rate": x.last_funding_rate,
                         "interval_hours": x.funding_interval_hours}).drop_duplicates("time_utc").sort_values("time_utc")


def main():
    for src, fn in (("kraken", kraken), ("binance", binance)):
        (OUT / src).mkdir(parents=True, exist_ok=True)
        for c in COINS:
            f = OUT / src / f"{c}.csv.gz"
            if f.exists():
                continue
            d = fn(c)
            if d is None:
                print(f"{src} {c}: none"); continue
            d.to_csv(f, index=False)
            print(f"{src} {c}: {len(d)} rates, {d.time_utc.iloc[0][:10]} to {d.time_utc.iloc[-1][:10]}", flush=True)


if __name__ == "__main__":
    main()
