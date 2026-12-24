"""Raw material for the check of B35 (does the return of a shared fall grow with its forced sales?), at MY OWN moments (falls_moments.pkl).   CACHE=DIR VENV_PYTHON forced_fetch.py kraken|interest|bitfinex   -> CACHE/ff
kraken: hourly forced and traded dollars of Kraken Futures' contracts | interest: open positions on Binance's perpetuals (archive "metrics", every 5 minutes) of ten large coins, the days around each fall: a gauge the author did not use | bitfinex: forced closures of the 24 h before each fall, and hourly volume.
Why this can't leak: finished public records, nothing after 2026-08-31."""
import io, json, os, sys, time, urllib.error, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd
C = Path(os.environ["CACHE"]); D = C / "ff"; D.mkdir(exist_ok=True); H = pd.Timedelta("1h"); ms = lambda t: int(pd.Timestamp(t).timestamp() * 1000)
def raw(u, n=10):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code in (400, 404): return None
        except Exception: pass
        time.sleep(min(60, 4 * (k + 1)))
    raise RuntimeError(u)
T = pd.read_pickle(C / "falls_moments.pkl")[0]
def krk(a):
    s, k, t0, t1 = a; o = {}; cur, stop = ms(t0) // 1000, ms(t1) // 1000
    while cur < stop:
        b = raw(f"https://futures.kraken.com/api/charts/v1/analytics/{s}/{k}?since={cur}&interval=3600")
        r = json.loads(b)["result"] if b else {}; t = r.get("timestamp") or []; o |= {x: float(v) for x, v in zip(t, r.get("data", [])) if x < stop}
        if not t or not r.get("more"): break
        cur = t[-1] + 3600
    x = pd.Series(o, dtype=float); x.index = pd.to_datetime(x.index, unit="s"); return x.sort_index()
def oi(a):
    c, d = a; f = D / f"oi_{c}_{d}.pkl"
    if f.exists(): return
    b = raw(f"https://data.binance.vision/data/futures/um/daily/metrics/{c}USDT/{c}USDT-metrics-{d}.zip")
    if b is None: pd.to_pickle(None, f); return
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0])); pd.to_pickle(pd.Series(x.sum_open_interest.to_numpy(float), pd.to_datetime(x.create_time)), f)
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "kraken":
        OC = "XBT ETH LTC XRP BCH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO FIL GRT TAO DOGE LINK SOL UNI XLM".split(); J = [(f"PI_{c}USD", k, "2020-02-26", "2022-04-01") for c in OC[:5] for k in ("liquidation-volume", "trade-volume")] + [(f"PF_{c}USD", k, "2022-04-01", "2026-09-01") for c in OC for k in ("liquidation-volume", "trade-volume")]
        with ThreadPoolExecutor(4) as ex: pd.to_pickle({(j[0], j[1]): r for j, r in zip(J, ex.map(krk, J))}, D / "kraken.pkl")
    if w == "interest":
        with ThreadPoolExecutor(12) as ex: list(ex.map(oi, sorted({(c, str((t - k * pd.Timedelta("1D")).date())) for t in T if t >= pd.Timestamp("2020-09-02") for k in (0, 1) for c in "BTC ETH XRP LTC ADA LINK DOGE SOL AVAX DOT".split()})))
    if w == "bitfinex":
        S = ("tBTCUSD", "tETHUSD", "tBTCF0:USTF0", "tETHF0:USTF0"); f = D / "bfx.json"; O = json.loads(f.read_text()) if f.exists() else {}
        for t in T[T >= "2019-08-01"]:
            if str(t) in O: continue
            a, z = ms(t - 24 * H), ms(t) - 1; R = {}; cur = a
            while True:
                r = json.loads(raw(f"https://api-pub.bitfinex.com/v2/liquidations/hist?start={cur}&end={z}&limit=500&sort=1")); r = [y[0] for y in r]; n = len(R)
                for y in r: R[str(y[1]), y[2], y[5], y[8]] = [y[2], y[4], y[5], y[6], y[8]]
                time.sleep(3)
                if len(R) == n: break
                cur = r[-1][2]
            v = 0.
            for s in S:
                q = json.loads(raw(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:{s}/hist?start={a}&end={z}&limit=24&sort=1")); v += sum(y[5] * y[2] for y in q); time.sleep(2.2)
            O[str(t)] = {"long": sum(y[2] * y[3] for y in R.values() if y[4] == 0 and y[2] > 0 and y[1] in S), "short": sum(-y[2] * y[3] for y in R.values() if y[4] == 0 and y[2] < 0 and y[1] in S), "traded": v, "records": len(R)}; f.write_text(json.dumps(O))
    print("done", w, flush=True)
