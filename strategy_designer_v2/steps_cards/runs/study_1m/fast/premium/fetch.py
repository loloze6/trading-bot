"""The other markets' hours, TO 2021-12-31 ONLY (nothing later is asked for): what the premium signals are made of.
  VENV_PYTHON fetch.py binance | coinbase | deribit | upbit | bitfinex      -> /root/premium_cache/<name>.pkl  (outside git; made again by the same command)
All free and public, no key; user agent "research-client" (FRED refuses it: the library's own there). A row is stamped at its hour's START and is known at the hour's end.
- binance: perpetual, spot and premium index, 1h, the 25 research coins against USDT (data.binance.vision, monthly files; perpetuals from 2020-01, spot from 2017-08)
- coinbase: closes in USD, 1h (final about 5 minutes after the hour on this feed, at once from its trades: us_buyers_premium.md)
- deribit: BTC and ETH perpetuals in USD, 1h (from 2018-08 and 2019-03), and their funding (from 2019-04-30)
- upbit: BTC, ETH, XRP in won, 1h; the won's rate from FRED, daily, used 7 days late
- bitfinex: BTC, ETH in USD and the dollar's lending rate (2 days, 30 days), 1h
Why this can't leak: a closed candle is final; every use shifts to the hour's end; the end date is in the requests."""
import io, json, re, sys, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "common")); import coins as cn
OUT = Path("/root/premium_cache"); OUT.mkdir(exist_ok=True); COINS = cn.common_record_coins(); END = pd.Timestamp("2022-01-01"); T = lambda s: int(pd.Timestamp(s).timestamp())
def get(u, miss=None):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code == 404 and miss is not None: return miss
            err = e; time.sleep(2 ** i)
        except Exception as e: err = e; time.sleep(2 ** i)
    raise err
def many(f, xs, n):
    with ThreadPoolExecutor(n) as ex: return list(ex.map(f, xs))
def wide(rows, col): return pd.DataFrame({k: v[col] for k, v in rows.items()})
def binance():
    months = [f"{m:%Y-%m}" for m in pd.date_range("2017-08-01", "2021-12-01", freq="MS")]; jobs = [(k, c, m) for k in ("perp", "spot", "premium") for c in COINS for m in months if k == "spot" or m >= "2020"]
    D = {"perp": "futures/um/monthly/klines", "spot": "spot/monthly/klines", "premium": "futures/um/monthly/premiumIndexKlines"}
    def one(j):
        k, c, m = j; b = get(f"https://data.binance.vision/data/{D[k]}/{c}USDT/1h/{c}USDT-1h-{m}.zip", b"")
        if not b: return None
        z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(11), low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
        return k, c, d.set_index(pd.to_datetime(d[0].astype("int64"), unit="ms")).rename(columns={1: "open", 2: "high", 3: "low", 4: "close", 7: "value", 10: "bought"})[["open", "high", "low", "close", "value", "bought"]]
    got = [x for x in many(one, jobs, 32) if x]; out = {}
    for k in D:
        r = {c: pd.concat([d for a, b, d in got if a == k and b == c]).sort_index() for c in COINS if any(a == k and b == c for a, b, _ in got)}; r = {c: d[~d.index.duplicated()] for c, d in r.items()}
        for col in ("open", "high", "low", "close", "value", "bought"): out[k, col] = wide(r, col).asfreq("1h")
    return out
def coinbase():
    have = {p["id"] for p in json.loads(get("https://api.exchange.coinbase.com/products"))}; step = 300 * 3600; jobs = [(c, t) for c in COINS if f"{c}-USD" in have for t in range(T("2017-01-01"), T(END), step)]
    def one(j):
        c, t = j; e = min(t + step - 3600, T(END) - 3600); f = lambda s: pd.Timestamp(s, unit="s").strftime("%Y-%m-%dT%H:%M:%SZ"); return c, json.loads(get(f"https://api.exchange.coinbase.com/products/{c}-USD/candles?granularity=3600&start={f(t)}&end={f(e)}", b"[]"))
    r = {}
    for c, x in many(one, jobs, 5): r.setdefault(c, []).extend(x)
    r = {c: pd.DataFrame(x, columns=["t", "low", "high", "open", "close", "volume"]).drop_duplicates("t") for c, x in r.items() if x}; r = {c: d.set_index(pd.to_datetime(d.t, unit="s")).sort_index() for c, d in r.items()}
    return {k: wide(r, k).asfreq("1h") for k in ("close", "volume")}
def deribit():
    B = "https://www.deribit.com/api/v2/public/"; r = {}
    for c, a in (("BTC", "2018-08-14"), ("ETH", "2019-03-14")):
        ts = list(range(T(a), T(END), 4000 * 3600)); x = [json.loads(get(f"{B}get_tradingview_chart_data?instrument_name={c}-PERPETUAL&start_timestamp={t}000&end_timestamp={min(t + 4000 * 3600, T(END)) - 3600}000&resolution=60"))["result"] for t in ts]
        d = pd.concat([pd.DataFrame({k: y[k] for k in ("ticks", "close", "volume")}) for y in x]).drop_duplicates("ticks"); d = d.set_index(pd.to_datetime(d.ticks, unit="ms"))
        ts = range(T("2019-04-30"), T(END), 700 * 3600); f = pd.concat([pd.DataFrame(json.loads(get(f"{B}get_funding_rate_history?instrument_name={c}-PERPETUAL&start_timestamp={t}000&end_timestamp={min(t + 700 * 3600, T(END)) - 1}000"))["result"]) for t in ts]).drop_duplicates("timestamp")
        f = f.set_index(pd.to_datetime(f.timestamp, unit="ms") - pd.Timedelta("1h")); d["funding"], d["index"] = f.interest_1h.reindex(d.index), f.index_price.reindex(d.index); r[c] = d    # Deribit stamps the hour's END: moved to its start like every row here
    return {k: wide(r, k).asfreq("1h") for k in ("close", "volume", "funding", "index")}
def upbit():
    jobs = [(c, t) for c in ("BTC", "ETH", "XRP") for t in range(T("2017-10-01") + 200 * 3600, T(END) + 200 * 3600, 200 * 3600)]
    def one(j):
        time.sleep(.5); c, t = j; return c, json.loads(get(f"https://api.upbit.com/v1/candles/minutes/60?market=KRW-{c}&count=200&to={pd.Timestamp(min(t, T(END)), unit='s').strftime('%Y-%m-%dT%H:%M:%SZ')}"))
    r = {}
    for c, x in many(one, jobs, 4): r.setdefault(c, []).extend(x)
    r = {c: pd.DataFrame(x).drop_duplicates("candle_date_time_utc") for c, x in r.items()}; r = {c: d.set_index(pd.to_datetime(d.candle_date_time_utc)).sort_index() for c, d in r.items()}
    w = pd.read_csv(io.BytesIO(urllib.request.urlopen("https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXKOUS&cosd=2017-01-01&coed=2021-12-31", timeout=60).read()), na_values="."); w = w.set_index(pd.to_datetime(w.iloc[:, 0])).iloc[:, 1].dropna()
    return {"close": wide(r, "trade_price").asfreq("1h"), "won": w}
def bitfinex():
    out = {}
    for n, k in (("BTC", "tBTCUSD"), ("ETH", "tETHUSD"), ("lend2", "fUSD:p2"), ("lend30", "fUSD:p30")):
        t, x = T("2016-08-01") * 1000, []
        while t < T(END) * 1000:
            y = json.loads(get(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:{k}/hist?limit=5000&sort=1&start={t}&end={T(END) * 1000 - 1}")); x += y; time.sleep(2.5)
            if len(y) < 2: break
            t = y[-1][0] + 1
        d = pd.DataFrame(x).drop_duplicates(0); out[n] = d.set_index(pd.to_datetime(d[0], unit="ms"))[2]
    return {"close": pd.DataFrame(out).sort_index()}
if __name__ == "__main__":
    n = sys.argv[1]; x = globals()[n](); pd.to_pickle(x, OUT / f"{n}.pkl")
    for k, d in x.items(): assert d.index[-1] < END, k; print(n, k, d.shape, d.index[0], d.index[-1], flush=True)
