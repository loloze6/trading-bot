"""Data of direction 15, TO 2024-12-31 ONLY: no file, no row from 2025 on is asked for (asserted on every table). Outside git, in ~/recent_cache.
  VENV_PYTHON recent/fetch.py spot | all | mark | minutes | binance | coinbase | deribit | upbit | bitfinex
- spot      Binance spot, 1h, the 25 research coins, 2017-08 to 2024-12: open high low close volume (coins) value (dollars)
- all       Binance spot, 1h close and value of every USDT pair ever listed, 2020-12 to 2024-12, dead ones in; the 4 final coins, dollars, currencies, leveraged tokens left out (cross_section_wide.ok)
- mark      Kraken Futures' MARK price, 1h, the 25 coins, 2022-03 to 2024-12 (rule 16)
- minutes   size/minutes.py's own fetcher, 2020-09 to 2024-12, in ~/binance_1m_recent
- the five others: premium/fetch.py's own code; only its dates (end of 2021 -> end of 2024) and its folder are changed in its text before it runs
Why this can't leak: a candle is stamped at its start and holds its own time; months after 2024-12 are not in any request."""
import io, json, re, sys, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; FAST = HERE.parent; sys.path[:0] = [str(FAST), str(FAST.parent)]
OUT = Path.home() / "recent_cache"; OUT.mkdir(exist_ok=True); END = pd.Timestamp("2025-01-01"); FINAL = {"ICP", "CVX", "QNT", "MANA"}
def get(u, miss=None):
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return miss
            err = e
        except Exception as e: err = e
        time.sleep(2 ** i)
    raise err
def month(j):
    c, m = j; b = get(f"https://data.binance.vision/data/spot/monthly/klines/{c}USDT/1h/{c}USDT-1h-{m}.zip")
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(8), low_memory=False); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    return c, d.set_index(pd.to_datetime(d[0].astype("int64"), unit="ms"))[[1, 2, 3, 4, 5, 7]].set_axis(["open", "high", "low", "close", "volume", "value"], axis=1)
def table(jobs, cols):
    with ThreadPoolExecutor(32) as ex: got = [x for x in ex.map(month, jobs) if x]
    D = {}
    for c, d in got: D.setdefault(c, []).append(d[cols])
    D = {c: (lambda x: x[~x.index.duplicated()].sort_index())(pd.concat(v)) for c, v in D.items()}; o = {k: pd.DataFrame({c: d[k] for c, d in D.items()}).asfreq("h") for k in cols}; assert o["close"].index[-1] < END; return o
def spot():
    import fast; return table([(c, str(m)) for c in fast.COINS for m in pd.period_range("2017-08", "2024-12", freq="M")], ["open", "high", "low", "close", "volume", "value"])
def every():
    import os; os.environ.setdefault("STUDY_CACHE", "/tmp"); import fetch_binance_daily as fb, cross_section_wide as wide
    p = [x.split("/")[-2] for x in fb.ls("data/spot/monthly/klines/", "/")]; p = [x for x in p if x.endswith("USDT") and x.isascii() and wide.ok(x) and x[:-4] not in FINAL]
    with ThreadPoolExecutor(32) as ex: K = list(ex.map(lambda x: [k[-11:-4] for k in fb.ls(f"data/spot/monthly/klines/{x}/1h/") if k.endswith(".zip")], p))
    J = [(x[:-4], m) for x, k in zip(p, K) for m in k if "2020-12" <= m <= "2024-12"]; print(len({j[0] for j in J}), "coins", len(J), "months", flush=True); return {k: v.astype("float32") if k == "value" else v for k, v in table(J, ["close", "value"]).items()}
def mark():
    import fast; A, Z = (int(pd.Timestamp(x).timestamp()) for x in ("2022-03-01", "2025-01-01")); step = 1500 * 3600
    def coin(c):
        r = []
        for a in range(A, Z, step): b = get(f"https://futures.kraken.com/api/charts/v1/mark/PF_{ {'BTC': 'XBT'}.get(c, c)}USD/1h?from={a}&to={min(a + step, Z) - 1}"); r += json.loads(b)["candles"] if b else []
        d = pd.DataFrame(r)
        if not len(d): return c, None
        s = d.close.astype(float).set_axis(pd.to_datetime(d.time, unit="ms")); return c, s[~s.index.duplicated()].sort_index()
    with ThreadPoolExecutor(5) as ex: o = pd.DataFrame({c: s for c, s in ex.map(coin, fast.COINS) if s is not None}).asfreq("h")
    assert o.index[-1] < END; return o
def minutes():
    sys.path[:0] = [str(FAST / "size"), str(FAST / "scales/share")]; import fast, minutes as m; fast.CHOOSE = "2024-12-31"; m.DIR = Path.home() / "binance_1m_recent"; m.MONTHS = [str(x) for x in pd.period_range("2020-09", "2024-12", freq="M")]; m.fetch("spot")
def premium(n):
    t = (FAST / "premium/fetch.py").read_text(); u = t.replace("2021-12-01", "2024-12-01").replace("coed=2021-12-31", "coed=2024-12-31").replace('END = pd.Timestamp("2022-01-01")', 'END = pd.Timestamp("2025-01-01")').replace("/root/premium_cache", str(OUT)); assert u.count("2024-12-01") == 1 and "2025-01-01" in u
    sys.argv = ["fetch.py", n]; exec(compile(u, str(FAST / "premium/fetch.py"), "exec"), {"__name__": "__main__", "__file__": str(FAST / "premium/fetch.py")})
if __name__ == "__main__":
    n = sys.argv[1]
    if n in ("spot", "all", "mark"):
        x = {"spot": spot, "all": every, "mark": mark}[n](); pd.to_pickle(x, OUT / f"{n}.pkl"); c = x if n == "mark" else x["close"]; print(n, c.shape, c.index[0], c.index[-1], flush=True)
    elif n == "minutes": minutes()
    else: premium(n)
