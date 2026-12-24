"""Direction 29, depth: Binance futures' archive of the money waiting near the price, put on hours.   VENV_PYTHON fetch.py book | price | clock | holes      -> /root/depth (outside git, resumes)
book: data.binance.vision/data/futures/um/daily/bookDepth/<COIN>USDT: every half minute or so, the money (USDT) of all orders within 1, 2, 3, 4, 5 % under (-) and over (+) the price. 25 research coins, 2023-01-01 to 2024-12-31.
  NOTHING FROM 2025 ON IS FETCHED (rule 18; `days` stops there, asserted).
KNOWN WHEN (why this can't leak): a row is counted known ONE MINUTE after its stamp. Hour H holds the rows stamped in (H - 61 min, H - 1 min]: known at H. Kept for each H: the average and the last row of that hour, the number of rows.
price: Binance futures' 1-minute candles, 2022-11 to 2024-12: for each H the price at H (open of the minute H:00), and at H + 1 minute (open of H:01: the price one can have after deciding at H), the money traded in the hour before H.
clock: are the stamps true? money / quantity within 1 % gives the book's own middle price; its moves against the 1-minute candles at shifts of -5 to +5 minutes, on 12 coin-days: the best shift must be 0.
PEPE trades there as 1000PEPE: shares and returns are the same."""
import io, random, sys, time, urllib.request, urllib.error, zipfile; from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
D = Path("/root/depth"); U = "https://data.binance.vision/data/futures/um/"; COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split(); FIRST, LAST = "2023-01-01", "2024-12-31"
sym = lambda c: ("1000PEPE" if c == "PEPE" else c) + "USDT"; days = [str(d.date()) for d in pd.date_range(FIRST, LAST)]; assert days[-1] == "2024-12-31"
def get(u):
    for i in range(6):
        try: z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(U + u, headers={"User-Agent": "research-client"}), timeout=60).read())); return z.read(z.namelist()[0])
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 ** i + random.random())
        except Exception: time.sleep(2 ** i + random.random())
    raise RuntimeError(u)
def raw(c, d):
    b = get(f"daily/bookDepth/{sym(c)}/{sym(c)}-bookDepth-{d}.zip")
    if b is None: return None
    x = pd.read_csv(io.BytesIO(b)); x["timestamp"] = pd.to_datetime(x.timestamp); x["percentage"] = x.percentage.astype(float); return x[x.percentage.isin([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])]
def book(c):
    f = D / f"book_{c}.pkl"
    if f.exists(): return c, "had"
    S, no = [], 0
    for d in days:
        x = raw(c, d)
        if x is None: no += 1; continue
        w = x.pivot_table(index="timestamp", columns="percentage", values="notional", aggfunc="last").sort_index().dropna(); w.columns = [int(k) for k in w.columns]; w["H"] = (w.index + pd.Timedelta("1min")).ceil("h"); g = w.groupby("H"); o = pd.concat({"sum": g.sum(), "last": g.last()}, axis=1); o["n"] = g.size(); S.append(o)
    x = pd.concat(S); s = x["sum"].groupby(level=0).sum(); n = x["n"].groupby(level=0).sum(); o = pd.concat({"mean": s.div(n, axis=0), "last": x["last"].groupby(level=0).last()}, axis=1); o["n"] = n; o = o[:LAST + " 23:00"]; o.to_pickle(f); return c, len(o), "hours", no, "days without a file"
def price(c):
    f = D / f"price_{c}.pkl"
    if f.exists(): return c, "had"
    S = []
    for m in pd.period_range("2022-11", "2024-12", freq="M"):
        b = get(f"monthly/klines/{sym(c)}/1m/{sym(c)}-1m-{m}.zip")
        if b is None: continue
        x = pd.read_csv(io.BytesIO(b), header=None, usecols=[0, 1, 7], skiprows=1 if b[:4] == b"open" else 0); x.index = pd.to_datetime(x[0], unit="ms"); S.append(x[[1, 7]].set_axis(["o", "v"], axis=1))
    x = pd.concat(S); x = x[~x.index.duplicated()]; H = x.index[x.index.minute == 0]; o = pd.DataFrame({"at": x.o.reindex(H), "after": x.o.reindex(H + pd.Timedelta("1min")).to_numpy()}); o["money"] = x.v.groupby((x.index + pd.Timedelta("1min")).ceil("h")).sum().reindex(H); o.to_pickle(f); return c, len(o)
def clock():
    r = random.Random(29); out = []
    for _ in range(12):
        c = r.choice(COINS[:16]); d = r.choice(days[200:]); x = raw(c, d); b = get(f"daily/klines/{sym(c)}/1m/{sym(c)}-1m-{d}.zip")
        if x is None or b is None: continue
        w = x[x.percentage.abs() == 1].assign(p=lambda q: q.notional / q.depth).pivot_table(index="timestamp", columns="percentage", values="p").mean(axis=1); k = pd.read_csv(io.BytesIO(b), header=None, usecols=[0, 1], skiprows=1 if b[:4] == b"open" else 0); k = pd.Series(k[1].to_numpy(), pd.to_datetime(k[0], unit="ms"))
        g = w.resample("1min").first().dropna(); s = pd.Series(w.index, w.index).resample("1min").first().reindex(g.index); q = np.log(g).diff(5); res = {}
        for m in range(-5, 6): z = np.log(pd.Series(np.interp((s + pd.Timedelta(minutes=m)).astype("int64"), k.index.astype("int64"), k.to_numpy()), g.index)).diff(5); res[m] = round(float(q.corr(z)), 3)
        best = max(res, key=res.get); out.append(best); print(c, d, "best shift, minutes:", best, res, flush=True)
    print("shifts:", out)
def holes():
    for c in COINS:
        n = pd.read_pickle(D / f"book_{c}.pkl")["n"]; n = n.squeeze(); full = pd.date_range(n.index[0], LAST + " 23:00", freq="h"); print(c, n.index[0], "hours missing", len(full) - len(n), "of", len(full), "| under 30 rows", int((n < 30).sum()), "| rows an hour, middle", int(n.median()))
if __name__ == "__main__":
    if sys.argv[1] in ("clock", "holes"): {"clock": clock, "holes": holes}[sys.argv[1]](); sys.exit()
    s = time.time()
    with ProcessPoolExecutor(13) as ex:
        for o in ex.map({"book": book, "price": price}[sys.argv[1]], COINS): print(*o, round((time.time() - s) / 60, 1), "min", flush=True)
