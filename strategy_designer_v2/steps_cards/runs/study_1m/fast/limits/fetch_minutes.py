"""One-minute candles for direction 5 (free, no key, nothing private sent). Large files: outside git, in STUDY_CACHE.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/fetch_minutes.py choose      Binance spot, first month listed to 2021-12: the minutes strategies are tested on
  ... fetch_minutes.py choose_perp   Binance perpetuals, 2020-01 to 2021-12 (a second market for the same test)
  ... fetch_minutes.py fills         2022-03 to 2022-12, Kraken Futures (trades, and its mark price) and Binance spot, ONLY for comparing which orders are filled (fills_check.py; the exception of rule 2)
  ... fetch_minutes.py fills26       2026-06 to 2026-08, the same three, the same use (fills only: the study session's yes, 2026-12-24)
Why this can't leak: `choose` files stop at 2021-12 (asserted on the rows); `fills` files have another folder that only fills_check.py opens, which computes no gain.
Files: <coin>.npz = t (minute's start, epoch minutes), o h l c, v (coins), tick by row's month (smallest price step seen written that month)."""
import io, json, os, sys, time, urllib.request, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); CACHE = Path(os.environ["STUDY_CACHE"]) / "min"; UA = {"User-Agent": "research-client"}
def get(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(1 + 2 * i)
        except Exception: time.sleep(1 + 2 * i)
    raise RuntimeError(u)
def month(j):
    root, pair, m = j; b = get(f"https://data.binance.vision/data/{root}/monthly/klines/{pair}/1m/{pair}-1m-{m}.zip")
    if b is None: return None
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(6), dtype=str); d = d[d[0].str.isdigit()]
    dec = max(int(d[c].str.rstrip("0").str.partition(".")[2].str.len().max()) for c in (1, 2, 3, 4))
    t = d[0].astype("int64").to_numpy(); t = np.where(t > 1e14, t // 1000, t) // 60000
    return t, *(d[c].astype(float).to_numpy() for c in range(1, 6)), np.full(len(d), 10.0 ** -dec)
def coin(a):
    name, root, c, months, last = a; f = CACHE / name / f"{c}.npz"
    if f.exists(): return c, "have"
    with ThreadPoolExecutor(6) as ex: got = [x for x in ex.map(month, [(root, f"{c}USDT", str(m)) for m in months]) if x]
    if not got: return c, 0
    A = [np.concatenate(x) for x in zip(*got)]; i = np.unique(A[0], return_index=True)[1]; A = [x[i] for x in A]
    assert A[0][-1] < pd.Timestamp(last).timestamp() / 60, (c, "rows after", last)
    f.parent.mkdir(parents=True, exist_ok=True); np.savez(f, **dict(zip(("t", "o", "h", "l", "c", "v", "tick"), A))); return c, len(A[0])
def kraken(c, kind="trade", folder=None, last="2023-01-01", first="2022-03-24"):
    f = CACHE / (folder or ("fills_kraken" if kind == "trade" else "fills_kraken_mark")) / f"{c}.npz"; f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists(): return c, "have"
    s = "XBT" if c == "BTC" else c; a, z = (int(pd.Timestamp(x).timestamp()) for x in (first, last)); W = 1900 * 60
    def part(x):
        b = get(f"https://futures.kraken.com/api/charts/v1/{kind}/PF_{s}USD/1m?from={x}&to={min(x + W, z) - 60}"); return json.loads(b)["candles"] if b else []
    with ThreadPoolExecutor(3) as ex: k = [q for p in ex.map(part, range(a, z, W)) for q in p]
    if not k: return c, 0
    d = pd.DataFrame(k); d["t"] = d.time.astype("int64") // 60000; d = d.drop_duplicates("t").sort_values("t"); d = d[d.t < z // 60]
    np.savez(f, t=d.t.to_numpy(), **{q[0]: d[q].astype(float).to_numpy() for q in ("open", "high", "low", "close", "volume")}); return c, len(d)
if __name__ == "__main__":
    import fast
    w = sys.argv[1]; J = {"choose": ("choose", "spot", "2017-08", "2021-12", "2022-01-01"), "choose_perp": ("choose_perp", "futures/um", "2020-01", "2021-12", "2022-01-01"), "fills": ("fills_binance", "spot", "2022-03", "2022-12", "2023-01-01"), "fills26": ("fills26_binance", "spot", "2026-06", "2026-08", "2026-09-01")}[w]
    ms = pd.period_range(J[2], J[3], freq="M")
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(coin, [(J[0], J[1], c, ms, J[4]) for c in fast.COINS]): print(*r, flush=True)
        if w == "fills26":
            for kind, f in (("trade", "fills26_kraken"), ("mark", "fills26_kraken_mark")):
                for r in ex.map(kraken, fast.COINS, [kind] * 99, [f] * 99, ["2026-09-01"] * 99, ["2026-06-01"] * 99): print("kraken", kind, *r, flush=True)
        if w == "fills":
            for kind in ("trade", "mark"):
                for r in ex.map(kraken, fast.COINS, [kind] * len(fast.COINS)): print("kraken", kind, *r, flush=True)
