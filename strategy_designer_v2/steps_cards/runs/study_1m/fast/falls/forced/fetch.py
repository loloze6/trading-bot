"""Dig 12: the free records of forced sales, and their traces.   VENV_PYTHON falls/forced/fetch.py bitfinex | kraken | premium | bursts      -> ~/forced_cache (outside git)
bitfinex: every liquidation of its public list, 2019-07-28 to 2026-08-31 (first record of a forced position only, is_match 0; the matches repeat it), and hourly traded volume of tBTCUSD, tETHUSD and the two perpetuals BTCF0, ETHF0
kraken: hourly liquidation-volume and trade-volume: the 5 old contracts (PI_: BTC ETH LTC XRP BCH) 2020-02-26 to 2022-12, today's (PF_) of our coins from 2022-03 | premium: Binance's premium index by the minute, BTC and ETH, 2020-01 on
bursts: Binance spot minutes, BTC and ETH, 2017-12 on, dollars traded and dollars bought by takers.      No key; none of the 4 final coins; nothing after 2026-08-31 is asked for or kept.
Why this can't leak: finished records, each stamped by its own time."""
import io, json, re, sys, time, urllib.error, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
D = Path.home() / "forced_cache"; END = pd.Timestamp("2026-09-01"); ms = lambda t: int(pd.Timestamp(t).timestamp() * 1000)
def get(u, raw=False):
    for k in range(12):
        try: b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read(); return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): raise
            time.sleep(min(60, 5 * (k + 1)))
        except Exception: time.sleep(min(60, 5 * (k + 1)))
    raise RuntimeError(u)
def bfx(q):
    f = D / f"bfx_{q}.pkl"; a, z = ms(q.start_time), min(ms(q.end_time.floor("s")) + 999, ms(END) - 1)
    if f.exists(): return pd.read_pickle(f)
    R, cur = {}, a
    while cur <= z:
        r = get(f"https://api-pub.bitfinex.com/v2/liquidations/hist?start={cur}&end={z}&limit=500&sort=1"); r = [y[0] for y in r]
        for y in r: R[(y[1], y[2], y[5], y[8])] = (y[2], y[4], y[5], y[6], y[8], y[9], y[11])
        if not r:      # neither a page under 500 nor an empty one proves the end (seen: 496, 498; empty with 19 days still to come): the month is over when the page read from its END holds nothing later
            e = [y[0] for y in get(f"https://api-pub.bitfinex.com/v2/liquidations/hist?start={cur}&end={z}&limit=500&sort=-1")]
            if not e: break
            cur += 3600000; time.sleep(.3); continue      # an hour on, and again
        cur = r[-1][2] if r[-1][2] > cur else cur + 1
        time.sleep(.3)
    d = pd.DataFrame(R.values(), columns=["t", "symbol", "amount", "price", "match", "sold", "got"]); d["t"] = pd.to_datetime(d.t, unit="ms"); d.to_pickle(f); print(q, len(d), flush=True); return d
def candles(s):
    o, cur = [], ms("2019-07-01")
    while cur < ms(END):
        r = get(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:{s}/hist?start={cur}&end={ms(END) - 1}&limit=10000&sort=1")
        if not r: break
        o += r; cur = r[-1][0] + 3600000; time.sleep(2)
        if len(r) < 10000: break
    d = pd.DataFrame(o); return pd.Series(d[5].to_numpy() * d[2].to_numpy(), pd.to_datetime(d[0], unit="ms"), name=s)
def krk(a):
    s, kind, t0, t1 = a; o, cur, stop = {}, int(pd.Timestamp(t0).timestamp()), int(pd.Timestamp(t1).timestamp())
    while cur < stop:
        try: r = get(f"https://futures.kraken.com/api/charts/v1/analytics/{s}/{kind}?since={cur}&interval=3600")["result"]
        except urllib.error.HTTPError as e: print(s, e.code); break
        t = r.get("timestamp") or []; o |= {x: float(v) for x, v in zip(t, r["data"]) if x < stop}
        if not t or not r.get("more"): break
        cur = t[-1] + 3600
    x = pd.Series(o, dtype=float).sort_index(); x.index = pd.to_datetime(x.index, unit="s"); return (kind, s), x
V = "https://data.binance.vision/"
def mon(a):
    kind, c, m = a; f = D / f"{kind}_{c}_{m}.pkl"
    if f.exists(): return
    p = f"data/futures/um/monthly/premiumIndexKlines/{c}USDT/1m/{c}USDT-1m-{m}.zip" if kind == "premium" else f"data/spot/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip"
    z = zipfile.ZipFile(io.BytesIO(get(V + p, True))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); t = x[0].to_numpy(); t = np.where(t > 1e14, t / 1000, t); i = pd.to_datetime(t, unit="ms")
    (pd.Series(x[4].to_numpy(), i) if kind == "premium" else pd.DataFrame({"close": x[4].to_numpy(), "usd": x[7].to_numpy(), "bought": x[10].to_numpy()}, i)).to_pickle(f)
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "bitfinex":
        with ThreadPoolExecutor(3) as ex: X = pd.concat(ex.map(bfx, pd.period_range("2019-07", "2026-08", freq="M")), ignore_index=True)
        X.to_pickle(D / "bitfinex.pkl"); pd.concat([candles(s) for s in ("tBTCUSD", "tETHUSD", "tBTCF0:USTF0", "tETHF0:USTF0")], axis=1).to_pickle(D / "bitfinex_volume.pkl"); print("done", len(X), X.t.min(), X.t.max())
    if w == "kraken":
        C = [c for c in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE LINK SOL UNI XLM".split()]; x = lambda c: {"BTC": "XBT"}.get(c, c); J = [(f"PI_{x(c)}USD", k, "2020-02-26", "2023-01-01") for c in ("BTC", "ETH", "LTC", "XRP", "BCH") for k in ("liquidation-volume", "trade-volume")] + [(f"PF_{x(c)}USD", k, "2022-03-01", "2026-09-01") for c in C for k in ("liquidation-volume", "trade-volume")]
        with ThreadPoolExecutor(4) as ex: R = dict(ex.map(krk, J))
        pd.DataFrame(R).to_pickle(D / "kraken.pkl"); print("done", {k: (str(v.index[0]), len(v)) for k, v in R.items() if len(v) and k[0][0] == "l"})
    if w in ("premium", "bursts"):
        k = {"premium": "premium", "bursts": "spot"}[w]; J = [(k, c, str(m)) for c in ("BTC", "ETH") for m in pd.period_range("2020-01" if w == "premium" else "2017-12", "2026-08", freq="M")]
        with ProcessPoolExecutor(3) as ex: list(ex.map(mon, J))
        for c in ("BTC", "ETH"): pd.concat([pd.read_pickle(D / f"{k}_{c}_{m}.pkl") for _, d, m in J if d == c]).sort_index().loc[lambda q: ~q.index.duplicated()].to_pickle(D / f"{w}_{c}.pkl")
        print("done")
