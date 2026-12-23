"""Daily bars of every USDT pair Binance spot ever listed, the ones since removed included (data.binance.vision, free, no key), to 2026-08.
  VENV_PYTHON runs/study_1m/fetch_binance_daily.py      -> STUDY_CACHE/binance_daily.pkl (close, traded value per day and pair)
Why this can't leak: each bar holds its own day; pairs are listed whatever happened to them later; nothing after 2026-08 is fetched."""
import io, os, re, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
B = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; UA = {"User-Agent": "research-client"}
CACHE = Path(os.environ["STUDY_CACHE"])
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
        except Exception as e: err = e
    raise err
def ls(prefix, delim=""):
    out, mark = [], ""
    while True:
        t = get(f"{B}?prefix={prefix}&marker={mark}" + (f"&delimiter={delim}" if delim else "")).decode()
        k = re.findall(r"<Prefix>([^<]+)</Prefix>", t)[1:] if delim else re.findall(r"<Key>([^<]+)</Key>", t)
        out += k
        if "<IsTruncated>true" not in t: return out
        m = re.search(r"<NextMarker>([^<]+)", t); mark = m[1] if m else k[-1]
def month(k):
    z = zipfile.ZipFile(io.BytesIO(get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None)
    d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype({0: "int64", 4: float, 7: float}); ms = d[0].where(d[0] < 1e14, d[0] // 1000)   # some files change from milliseconds to microseconds inside
    return pd.DataFrame({"day": pd.to_datetime(ms, unit="ms").dt.normalize(), "pair": k.split("/")[4], "close": d[4], "value": d[7]})
if __name__ == "__main__":
    pairs = [p.split("/")[-2] for p in ls("data/spot/monthly/klines/", "/")]; pairs = [p for p in pairs if p.endswith("USDT") and p.isascii()]
    with ThreadPoolExecutor(24) as ex:
        keys = [k for ks in ex.map(lambda p: ls(f"data/spot/monthly/klines/{p}/1d/"), pairs) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2026-08"]
        print(len(pairs), "pairs", len(keys), "months", flush=True); got = list(ex.map(month, keys))
    d = pd.concat(got); d.to_pickle(CACHE / "binance_daily.pkl"); print("done", d.shape, d.day.min(), d.day.max(), flush=True)
