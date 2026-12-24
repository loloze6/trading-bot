"""Hours of bitcoin and ether on Coinbase, Bitfinex and Deribit's index, 2016-01 to 2021-12, the checker's own copy (public, no key).  CACHE=DIR VENV_PYTHON fetch_us.py
Why this can't leak: finished candles stamped at their start; nothing after 2021-12-31 is asked for."""
import json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
D = Path(os.environ["CACHE"]) / "us"; D.mkdir(exist_ok=True); A, Z = pd.Timestamp("2016-01-01"), pd.Timestamp("2021-12-31 23:00"); ms = lambda t: int(t.timestamp() * 1000)
def get(u):
    for k in range(9):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read())
        except Exception as e: err = e; time.sleep(min(2 ** k, 20))
    raise RuntimeError(f"{u}: {err}")
def coinbase(p):
    def part(a): b = min(a + pd.Timedelta(hours=299), Z); return get(f"https://api.exchange.coinbase.com/products/{p}/candles?granularity=3600&start={a.isoformat()}Z&end={b.isoformat()}Z")
    with ThreadPoolExecutor(3) as ex: r = [x for q in ex.map(part, pd.date_range(A, Z, freq="300h")) for x in q]
    return pd.Series({pd.Timestamp(x[0], unit="s"): float(x[4]) for x in r}).sort_index()
def bitfinex(s):
    out, a = {}, A
    while a <= Z:
        r = get(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:{s}/hist?limit=10000&sort=1&start={ms(a)}&end={ms(Z)}"); out |= {pd.Timestamp(x[0], unit="ms"): float(x[2]) for x in r}; 
        if len(r) < 10000: break
        a = pd.Timestamp(r[-1][0], unit="ms") + pd.Timedelta(hours=1); time.sleep(3)
    return pd.Series(out).sort_index()
def deribit(c):
    def part(a): return get(f"https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name={c}-PERPETUAL&start_timestamp={ms(a)}&end_timestamp={ms(min(a + pd.Timedelta(days=30), Z + pd.Timedelta(hours=1)))}")["result"]
    with ThreadPoolExecutor(3) as ex: r = [x for q in ex.map(part, pd.date_range("2019-04-01", Z, freq="30D")) for x in q]
    return pd.Series({pd.Timestamp(x["timestamp"], unit="ms"): float(x["index_price"]) for x in r}).sort_index()        # stamped at the hour's END: the price then
if __name__ == "__main__":
    J = {"cb_BTC": (coinbase, "BTC-USD"), "cb_ETH": (coinbase, "ETH-USD"), "bfx_BTC": (bitfinex, "tBTCUSD"), "drb_BTC": (deribit, "BTC")}
    def go(n):
        f, a = J[n]; p = D / f"{n}.pkl"
        if not p.exists(): f(a).to_pickle(p)
        s = pd.read_pickle(p); return n, s.index[0], s.index[-1], len(s)
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(go, J): print(*r, flush=True)
