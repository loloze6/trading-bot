"""Checker B's own fetch for pair_crowd_120, 2021-10-01 to 2024-12-31 at the latest (rule 18: no later day is asked for; the 4 final coins are never asked for). Outside git: /root/d/crowd.
  VENV_PYTHON fetch.py klines | holes | funding | metrics      resumable
klines: Binance USDT perpetuals, 1h, every name on file (dead ones in), monthly files; holes: the daily file of each day a monthly file lacks, between a name's first and last hour, and a whole month missing; metrics: the daily 5-minute files of the coins and days base.need() names."""
import io, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
D = Path("/root/d/crowd"); WEB = "https://data.binance.vision/"; S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?"; FINAL = {"ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT"}
NOT = {"BTCDOMUSDT", "DEFIUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT", "USDCUSDT", "BUSDUSDT", "TUSDUSDT", "FDUSDUSDT", "USDPUSDT"}; MONTHS = [str(p) for p in pd.period_range("2021-10", "2024-12", freq="M")]; LAST = pd.Timestamp("2024-12-31")
def get(u):
    for i in range(7):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 ** i / 2)
        except Exception: time.sleep(2 ** i / 2)
    raise RuntimeError(u)
def ls(prefix, delimiter=""):
    out, mark = [], ""
    while True:
        x = get(S3 + urllib.parse.urlencode({"prefix": prefix, "delimiter": delimiter, "marker": mark})).decode(); out += re.findall(r"<CommonPrefixes><Prefix>([^<]+)" if delimiter else r"<Key>([^<]+)</Key>", x)
        if "<IsTruncated>true" not in x: return out
        mark = re.findall(r"<NextMarker>([^<]+)", x)[0] if delimiter else out[-1]
def table(b, cols):
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=cols, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].to_numpy(float)
def names():
    f = D / "names.json"
    if not f.exists(): f.write_text(json.dumps(sorted(x.split("/")[-2] for x in ls("data/futures/um/monthly/klines/", "/"))))
    return [c for c in json.loads(f.read_text()) if c.endswith("USDT") and c not in FINAL | NOT]
def one(path, out, cols):
    if out.exists(): return 1
    day = re.search(r"(\d{4}-\d\d(-\d\d)?)\.zip$", path)[1]; assert day[:7] <= "2024-12" and not any(c in path for c in FINAL); b = get(WEB + path)
    np.save(out, table(b, cols) if b else np.zeros((0, len(cols)))); return int(b is not None)
def run(jobs, n):
    t0 = time.time(); k = 0
    with ThreadPoolExecutor(n) as ex:
        for i, r in enumerate(ex.map(lambda a: one(*a), jobs)):
            k += r
            if i % 5000 == 0: print(i, "of", len(jobs), round(time.time() - t0), "s", flush=True)
    print("asked", len(jobs), "on file", k, round(time.time() - t0), "s", flush=True)
K = [0, 1, 2, 3, 4, 5, 7]      # open time, open, high, low, close, coins, dollars
def monthly(kind, sub):
    def f(c): return [x for x in ls(f"data/futures/um/monthly/{kind}/{c}/{sub}") if x.endswith(".zip") and x[-11:-4] in MONTHS]
    with ThreadPoolExecutor(24) as ex: return {c: x for c, x in zip(names(), ex.map(f, names()))}
def main(w):
    for x in ("k", "kd", "f", "m"): (D / x).mkdir(parents=True, exist_ok=True)
    if w == "klines": L = monthly("klines", "1h/"); (D / "list_k.json").write_text(json.dumps(L)); run([(p, D / "k" / f"{c}-{p[-11:-4]}.npy", K) for c, x in L.items() for p in x], 32)
    if w == "holes":
        L = json.loads((D / "list_k.json").read_text()); jobs = []; all_hours = pd.date_range("2021-10-01", "2024-12-31 23:00", freq="h"); dead = 0
        for c, x in L.items():
            if not x: continue
            t = pd.DatetimeIndex(pd.to_datetime(np.concatenate([np.load(D / "k" / f"{c}-{p[-11:-4]}.npy")[:, 0] for p in x]).astype("int64"), unit="ms")); a, z = t.min(), max(t.max(), pd.Timestamp(x[-1][-11:-4]) + pd.offsets.MonthEnd(0)); miss = all_hours[(all_hours >= a) & (all_hours <= z)].difference(t).normalize().unique(); jobs += [(f"data/futures/um/daily/klines/{c}/1h/{c}-1h-{d:%Y-%m-%d}.zip", D / "kd" / f"{c}-{d:%Y-%m-%d}.npy", K) for d in miss if d <= LAST]
        print("days with an hour missing in the monthly files:", len(jobs), "names", len({j[1].name.split("-")[0] for j in jobs})); run(jobs, 32)
    if w == "funding": L = monthly("fundingRate", ""); run([(p, D / "f" / f"{c}-{p[-11:-4]}.npy", [0, 1, 2]) for c, x in L.items() for p in x], 32)
    if w == "metrics":
        import base; jobs = [(c, d) for c, ds in base.need().items() for d in ds]; print("coin-days", len(jobs)); t0 = time.time(); k = 0
        def m(a):
            c, d = a; assert d <= "2024-12-31" and c not in FINAL; o = D / "m" / f"{c}-{d}.npy"
            if o.exists(): return 1
            b = get(f"{WEB}data/futures/um/daily/metrics/{c}/{c}-metrics-{d}.zip")
            if b is None: np.save(o, np.zeros((0, 6))); return 0
            z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0])); q = pd.to_datetime(x.create_time).astype("datetime64[ns]").astype("int64") // 10**9; np.save(o, np.column_stack([q, *[pd.to_numeric(x[v], errors="coerce") for v in ("sum_open_interest_value", "count_toptrader_long_short_ratio", "sum_toptrader_long_short_ratio", "count_long_short_ratio", "sum_taker_long_short_vol_ratio")]])); return 1
        with ThreadPoolExecutor(48) as ex:
            for i, r in enumerate(ex.map(m, jobs)):
                k += r
                if i % 5000 == 0: print(i, round(time.time() - t0), "s", flush=True)
        print("asked", len(jobs), "on file", k, round(time.time() - t0), "s")
if __name__ == "__main__": main(sys.argv[1])
