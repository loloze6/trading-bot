"""Dig 8, `crowd_long`: who is long on Binance's perpetuals, to 2026-08-31 (nothing later is asked for). Free archive, no key.   VENV_PYTHON crowd_long/fetch.py others | ours | bitcoin | prices -> /root/cache/crowd (outside git, resumes)
Five-minute figures put on hours: all_n = accounts long over accounts short, ALL accounts; top_n = the same among the LARGE accounts (Binance: the fifth with the largest margin), one account one vote; top_size = the large accounts' long money over their short money; oi, oi_usd = open contracts; taker = bought over sold.
KNOWN WHEN (why this can't leak): rise/fetch.py's rule: a five-minute row counts as known 10 minutes after its stamp; hour H holds the last row known at H, no older than 70 minutes.
others: 15 coins NOT among our 25 (SOL BNB LINK UNI ETC XLM NEO IOTA DASH VET COMP SUSHI THETA AXS SAND; the 4 final coins are not read), from 2021-12, the judges.   ours: our 25, from 2021-12, with top_n, which rise did not keep.   bitcoin: from 2020-09.
prices: Binance's perpetual, hourly closes, stamped at the hour's end, for the 15 others, 2021-10 on."""
import io, sys, time, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor; from pathlib import Path
import pandas as pd
D = Path("/root/cache/crowd"); D.mkdir(parents=True, exist_ok=True); sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "rise")); import importlib.util as iu
sp = iu.spec_from_file_location("rise_fetch", Path(__file__).resolve().parent.parent / "rise/fetch.py"); RF = iu.module_from_spec(sp); sp.loader.exec_module(RF)
OURS = RF.COINS; OTHERS = "SOL BNB LINK UNI ETC XLM NEO IOTA DASH VET COMP SUSHI THETA AXS SAND".split(); LAST = "2026-08-31"
def day(a):
    c, d = a; x = RF.table(f"{RF.A}daily/metrics/{RF.sym(c)}/{RF.sym(c)}-metrics-{d}.zip")
    if x is None: return None
    t = pd.to_datetime(x.iloc[:, 0], format="mixed"); y = x.iloc[:, 2:8].apply(pd.to_numeric, errors="coerce").set_axis(["oi", "oi_usd", "top_n", "top_size", "all_n", "taker"], axis=1).set_index(t); y["stamp"] = y.index; g = y.groupby((y.index + pd.Timedelta("10min")).ceil("h")); o = g[["oi", "oi_usd", "top_n", "top_size", "all_n", "stamp"]].last(); o["taker"] = g.taker.mean(); return o[(o.index - o.stamp) <= pd.Timedelta("70min")].drop(columns="stamp")
def coin(a):
    c, first = a; f = D / f"{c}_{first[:4]}.pkl"
    if f.exists(): return c, "had"
    with ThreadPoolExecutor(14) as ex: got = [x for x in ex.map(day, [(c, str(d.date())) for d in pd.date_range(first, LAST if first > "2021" else "2021-12-31")]) if x is not None]
    if not got: return c, "nothing"
    x = pd.concat(got); x = x[~x.index.duplicated(keep="last")].sort_index()[:LAST + " 23:59"]; x.to_pickle(f); return c, len(x), str(x.index[0])[:10], str(x.index[-1])[:10]
def month(a):
    c, m = a; b = RF.get(f"{RF.A}monthly/klines/{c}USDT/1h/{c}USDT-1h-{m}.zip")
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(io.BytesIO(z.read(z.namelist()[0])), header=None, usecols=[0, 4], low_memory=False).apply(pd.to_numeric, errors="coerce").dropna(); return c, pd.Series(x[4].to_numpy(), pd.to_datetime(x[0], unit="ms") + pd.Timedelta("1h"))
if __name__ == "__main__":
    k, w = sys.argv[1], time.time()
    if k == "prices":
        with ThreadPoolExecutor(24) as ex: got = [g for g in ex.map(month, [(c, m) for c in OTHERS for m in pd.period_range("2021-10", "2026-08", freq="M")]) if g]
        o = pd.DataFrame({c: pd.concat([s for q, s in got if q == c]).groupby(level=0).last() for c in OTHERS})[:LAST + " 23:59"]; o.to_pickle(D / "others_price.pkl"); print(o.shape, o.isna().sum().to_dict())
    else:
        with ProcessPoolExecutor(3) as ex:
            for o in ex.map(coin, {"others": [(c, "2021-12-01") for c in OTHERS], "ours": [(c, "2021-12-01") for c in OURS], "bitcoin": [("BTC", "2020-09-01")]}[k]): print(*o, round((time.time() - w) / 60, 1), "min", flush=True)
