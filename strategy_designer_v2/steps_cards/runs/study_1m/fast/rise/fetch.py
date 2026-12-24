"""Dig 1, `rise`: what speaks of all coins at once, hours, 2021-07 to 2026-08-31 (nothing later is asked for). Public, free, no key.   VENV_PYTHON rise/fetch.py metrics | book | us | fear | funding | model      -> /root/cache/rise (outside git; resumes)
Our 25 coins. Every row is stamped by the hour H at which it is KNOWN:
 metrics  Binance's archive of who holds what, a row every 5 minutes (positions/fetch_metrics.py's rule: the last row stamped at or before H - 10 minutes, not older than 70): open contracts, share long of all accounts, of the large by size, buyers' over sellers' volume
 book     Binance's archive of the money waiting within 1 % under and over the price (depth/fetch.py's rule: average of the rows of (H - 61 min, H - 1 min]), from 2023-01
 us       BTC and ETH in dollars on Coinbase, Bitfinex and Kraken spot, hours (premium's signal; its other references are left out)
 fear     Deribit's index of the swing options expect over 30 days, BTC, hours
 funding  Binance's paid rate, each 8 hours
 model    learning_trees_4h's sayings from 2022 (closed as a strategy; its sayings are material): taught again as in the reading
Why this can't leak: closed hours only, archives read at the delays above; whether Binance corrected old rows cannot be seen."""
import io, json, sys, time, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
D = Path("/root/cache/rise"); D.mkdir(parents=True, exist_ok=True); FIRST, LAST = "2021-07-01", "2026-08-31"; COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); sym = lambda c: ("1000PEPE" if c == "PEPE" else c) + "USDT"; A = "https://data.binance.vision/data/futures/um/"
def get(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            err = e; time.sleep(min(2 ** i, 30))
        except Exception as e: err = e; time.sleep(min(2 ** i, 30))
    raise err
def table(u, **k): b = get(u); return None if b is None else pd.read_csv(io.BytesIO((lambda z: z.read(z.namelist()[0]))(zipfile.ZipFile(io.BytesIO(b)))), **k)
def one_metrics(a):
    c, d = a; x = table(f"{A}daily/metrics/{sym(c)}/{sym(c)}-metrics-{d}.zip")
    if x is None: return None
    t = pd.to_datetime(x.iloc[:, 0], format="mixed"); y = x.iloc[:, 2:8].apply(pd.to_numeric, errors="coerce").set_axis(["oi", "oi_usd", "top_n", "top_size", "all_n", "taker"], axis=1).set_index(t); y["stamp"] = y.index; g = y.groupby((y.index + pd.Timedelta("10min")).ceil("h")); o = g[["oi", "oi_usd", "top_size", "all_n", "stamp"]].last(); o["taker"] = g.taker.mean(); return o[(o.index - o.stamp) <= pd.Timedelta("70min")].drop(columns="stamp")
def one_book(a):
    c, d = a; x = table(f"{A}daily/bookDepth/{sym(c)}/{sym(c)}-bookDepth-{d}.zip")
    if x is None: return None
    x = x[x.percentage.astype(float).abs() == 1]; w = x.assign(p=x.percentage.astype(float)).pivot_table(index="timestamp", columns="p", values="notional", aggfunc="last").dropna(); w.index = pd.to_datetime(w.index); g = w.groupby((w.index + pd.Timedelta("1min")).ceil("h")); o = g.sum().set_axis(["sell_side" if k > 0 else "buy_side" for k in w.columns], axis=1); o["n"] = g.size(); return o
def coin(a):
    kind, c = a; f = D / f"{kind}_{c}.pkl"
    if f.exists(): return c, "had"
    days = [str(d.date()) for d in pd.date_range("2023-01-01" if kind == "book" else FIRST, LAST)]; fn = one_book if kind == "book" else one_metrics
    with ThreadPoolExecutor(10) as ex: got = [x for x in ex.map(fn, [(c, d) for d in days]) if x is not None]
    if not got: return c, "nothing"
    x = pd.concat(got); x = x.groupby(level=0).sum() if kind == "book" else x[~x.index.duplicated(keep="last")].sort_index(); x = x[:LAST + " 23:59"]; x.to_pickle(f); return c, len(x), str(x.index[0])[:10], len(days) - len(got), "days without a file"
def archive(kind):
    w = time.time()
    with ProcessPoolExecutor(5) as ex:
        for o in ex.map(coin, [(kind, c) for c in COINS]): print(kind, *o, round((time.time() - w) / 60, 1), "min", flush=True)
def us():
    T0, T1 = pd.Timestamp(FIRST), pd.Timestamp(LAST + " 23:00"); out = {}; iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")
    def cb(a): p, t = a; r = json.loads(get(f"https://api.exchange.coinbase.com/products/{p}-USD/candles?granularity=3600&start={iso(t)}&end={iso(t + pd.Timedelta(hours=299))}")); return {pd.Timestamp(x[0], unit="s"): float(x[4]) for x in r}
    def bf(a): p, t = a; time.sleep(1); r = json.loads(get(f"https://api-pub.bitfinex.com/v2/candles/trade:1h:t{p}USD/hist?start={int(t.timestamp()) * 1000}&end={int((t + pd.Timedelta(hours=4999)).timestamp()) * 1000}&limit=5000&sort=1")); return {pd.Timestamp(x[0], unit="ms"): float(x[2]) for x in r}
    for n, fn, step, k in (("coinbase", cb, 300, 4), ("bitfinex", bf, 5000, 1)):
        for p in ("BTC", "ETH"):
            with ThreadPoolExecutor(k) as ex: d = {q: v for m in ex.map(fn, [(p, t) for t in pd.date_range(T0, T1, freq=f"{step}h")]) for q, v in m.items()}
            s = pd.Series(d).sort_index()[:T1]; s.index += pd.Timedelta("1h"); out[n, p] = s; print(n, p, len(s), s.index[0], s.index[-1], flush=True)      # known at the hour's end
    loc = Path(__file__).resolve().parents[6] / "trading-bot/local_data"
    for p in ("BTC", "ETH"): x = pd.read_csv(loc / f"kraken_{p}USD_1h.csv", usecols=["timestamp", "close"]); s = x.close.set_axis(pd.to_datetime(x.timestamp)); s.index += pd.Timedelta("1h"); out["kraken", p] = s[~s.index.duplicated()][FIRST:LAST + " 23:59"]
    pd.DataFrame(out).to_pickle(D / "us.pkl")
def fear():
    d, e, a = {}, int(pd.Timestamp(LAST + " 23:00").timestamp()) * 1000, int(pd.Timestamp(FIRST).timestamp()) * 1000
    while e > a:
        r = json.loads(get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&start_timestamp={a}&end_timestamp={e}&resolution=3600"))["result"]; d.update({pd.Timestamp(x[0], unit="ms"): x[4] for x in r["data"]}); q = r.get("continuation")
        if not q or q >= e: break
        e = q
    s = pd.Series(d).sort_index(); s.index += pd.Timedelta("1h"); s.to_pickle(D / "fear.pkl"); print("fear", len(s), s.index[0], s.index[-1])
def funding():
    def one(a): c, m = a; x = table(f"{A}monthly/fundingRate/{sym(c)}/{sym(c)}-fundingRate-{m}.zip"); return None if x is None else pd.Series(x.iloc[:, 2].astype(float).to_numpy(), pd.to_datetime(x.iloc[:, 0], unit="ms").dt.ceil("h"))
    out = {}
    with ThreadPoolExecutor(20) as ex:
        for c in COINS: g = [x for x in ex.map(one, [(c, str(m)) for m in pd.period_range(FIRST, LAST, freq="M")]) if x is not None]; s = pd.concat(g); out[c] = s[~s.index.duplicated()]
    x = pd.DataFrame(out).sort_index(); x.to_pickle(D / "funding.pkl"); print("funding", x.shape, x.index[0], x.index[-1])
def model():
    from multiprocessing import get_context
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "learning")); import final as F, signals as S, fast
    X, b = S.build(fast.COINS, F.LAST, S.load(fast.COINS, F.LAST, "hours_final")); Q = pd.date_range("2022-01-01", "2026-10-01", freq="QS"); F.JOBS = {"candidate": ("", X, b, None)}
    with get_context("fork").Pool(3) as p: got = p.map(F.part, [("candidate", Q[i:i + 2]) for i in range(len(Q) - 1)][::-1], chunksize=1)[::-1]
    s, w = (pd.concat([g[j] for g in got]).reindex(b["close"].index) for j in (1, 2)); m = (s * w * b["s"] * 2).where(b["age"] >= 2160)["2022":]; m.index += pd.Timedelta("1h"); m.to_pickle(D / "model.pkl"); c = b["close"].copy(); c.index += pd.Timedelta("1h"); c["2021-07":].to_pickle(D / "spot.pkl"); print("model", m.shape)
if __name__ == "__main__": k = sys.argv[1]; archive(k) if k in ("metrics", "book") else {"us": us, "fear": fear, "funding": funding, "model": model}[k]()
