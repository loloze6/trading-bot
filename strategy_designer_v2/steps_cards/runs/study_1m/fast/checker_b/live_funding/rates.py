"""Checker B: Kraken's own funding, Binance's, and the file charged today. Only the coins named here are opened."""
import io, json, urllib.request, zipfile; from functools import lru_cache; from pathlib import Path
import numpy as np, pandas as pd
R = Path("/home/user/trading-bot"); L = R / "trading-bot/local_data"; END = "2026-08-31 23:59"; Z = zipfile.ZipFile("/root/d/krfund.zip")
COINS = "AAVE ADA ALGO ATOM AVAX BCH BTC CRV DOGE DOT ETH FIL GRT INJ LDO LTC NEAR TRX XRP XLM SOL UNI LINK SHIB".split(); assert len(COINS) == 24 and not {"ICP", "CVX", "QNT", "MANA"} & set(COINS)
PF = lambda c: f"PF_{'XBT' if c == 'BTC' else c}USD"
@lru_cache(None)
def export(n):
    d = pd.read_csv(Z.open(f"exports/{n}.csv")); s = pd.Series(d.relative_rate.to_numpy(float), pd.to_datetime(d.timestamp)).sort_index(); return s[~s.index.duplicated()]
def hours(s, top=8): return (-s.index.to_series().diff(-1).dt.total_seconds() / 3600).fillna(1).clip(0, top)
def stamp(x): return pd.to_datetime(x, utc=True, format="ISO8601").dt.tz_localize(None)
def file(c):
    d = pd.read_csv(L / f"krakenfutures_{c}USD_funding_1h.csv"); s = pd.Series(d.funding_rate.to_numpy(float), stamp(d.timestamp)).sort_index()[:END]; return s[~s.index.duplicated()]
def binance(c):
    f = R / f"live_preparation/funding/data/binance/{c}.csv.gz"
    if not f.exists(): s = file(c)[:"2025-12-01"]; return s * hours(s)      # the file's stand-in rows ARE Binance's (rate per hour x its hours)
    d = pd.read_csv(f); return pd.Series(d.rate.to_numpy(float), stamp(d.time_utc)).sort_index()[:END]
def api(c):
    f = Path(f"/root/d/kf_{PF(c)}.json")
    if not f.exists(): f.write_bytes(urllib.request.urlopen(urllib.request.Request(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={PF(c)}", headers={"User-Agent": "research-client"}), timeout=60).read())
    d = json.loads(f.read_text())["rates"]; s = pd.Series([x["relativeFundingRate"] for x in d], pd.to_datetime([x["timestamp"] for x in d]).tz_localize(None)).sort_index(); return s[:END]
def own(c, per_hour=True):
    """Kraken's own funding by payment; per_hour: a row counts for the hours to the next one (at most 4), else a 4-hour row counts once."""
    e = export(PF(c)); a = api(c); s = pd.concat([e, a[a.index > e.index[-1]]])[:END]; H = hours(s, 4); return s * (H if per_hour else H.where(H < 4, 1))
