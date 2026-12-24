"""Direction 21, part 1: the 25 most traded coins of each quarter 2022-2024, made again from Binance's archive before the author's table exists and before opening its lists.
  CACHE=DIR VENV_PYTHON moving_lists.py    -> moving_lists.json
From the words of its RUN.md: dollar perpetuals (…USDT), dollars traded summed over the quarter before, listed 90 days at the quarter's start, still trading the day before it, dead ones in.
My choices where it is silent: indices (DEFI, BTCDOM, FOOTBALL, BLUEBIRD) and stablecoins are no coins; the 4 final coins (ICP, CVX, QNT, MANA) are never read; days absent from a monthly file taken from the daily one.
(b): the same among coins whose Kraken contract (PF_…USD, still listed today) was open at the quarter's start.
Why this can't leak: a list uses the days before its quarter only; no month after 2024-12 is asked for."""
import io, json, os, re, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import fetch_all_15m as A
D = Path(os.environ["CACHE"]) / "perp1d"; D.mkdir(exist_ok=True); FINAL = {"ICP", "CVX", "QNT", "MANA"}; NOT = {"DEFI", "BTCDOM", "FOOTBALL", "BLUEBIRD", "USDC", "BUSD", "TUSD", "FDUSD", "USTC_"}; V = "https://data.binance.vision/"
def read(k):
    z = zipfile.ZipFile(io.BytesIO(A.get(V + k))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=range(9), low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); x.index = pd.to_datetime(x[0], unit="ms"); return x[[1, 2, 3, 4, 7]].set_axis(["open", "high", "low", "close", "dollars"], axis=1)
def pair(p):
    f = D / f"{p}.pkl"
    if f.exists(): return pd.read_pickle(f)
    ks = [k for k in A.ls(f"data/futures/um/monthly/klines/{p}/1d/", "Key") if k.endswith(".zip") and k[-11:-4] <= "2024-12"]
    if not ks: x = pd.DataFrame(columns=["open", "high", "low", "close", "dollars"])
    else:
        x = pd.concat([read(k) for k in ks]).sort_index(); x = x[~x.index.duplicated()]; gone = [d for d in pd.date_range(x.index[0], x.index[-1]) if d not in x.index]; add = []
        for d in gone:
            try: add.append(read(f"data/futures/um/daily/klines/{p}/1d/{p}-1d-{d:%Y-%m-%d}.zip"))
            except RuntimeError: pass
        if add: x = pd.concat([x] + add).sort_index()
    x.to_pickle(f); return x
base = lambda p: re.sub(r"^(1000000|1000)", "", p[:-4]).replace("SHIB1000", "SHIB")
if __name__ == "__main__":
    P = [k.split("/")[-2] for k in A.ls("data/futures/um/monthly/klines/", "Prefix")]; P = [p for p in P if p.isascii() and re.fullmatch(r"[A-Z0-9]+USDT", p) and base(p) not in FINAL | NOT]
    with ThreadPoolExecutor(16) as ex: X = {p: x for p, x in ((p, x[:x.index[x.dollars > 0][-1]]) for p, x in zip(P, ex.map(pair, P)) if len(x) and (x.dollars > 0).any())}     # the archive keeps flat bars after a contract stops
    print(len(P), "pairs,", len(X), "with days to 2024", flush=True)
    K = {i["symbol"][3:-3].replace("XBT", "BTC"): i["openingDate"][:10] for i in json.loads(A.get("https://futures.kraken.com/derivatives/api/v3/instruments"))["instruments"] if i["symbol"].startswith("PF_") and i["symbol"].endswith("USD") and "openingDate" in i}
    out = {"a": {}, "b": {}, "26th to 30th": {}, "dead in the quarter": {}}
    for q in pd.period_range("2022Q1", "2024Q4", freq="Q"):
        s = q.start_time.normalize(); a = (q - 1).start_time.normalize(); y = s - pd.Timedelta("1D"); r = {p: float(x.dollars[a:y].sum()) for p, x in X.items() if x.index[0] <= s - pd.Timedelta("90D") and x.index[-1] >= y}; r = sorted(r, key=r.get, reverse=True); out["a"][str(q)] = r[:25]; out["26th to 30th"][str(q)] = r[25:30]
        out["b"][str(q)] = [p for p in r if base(p) in K and K[base(p)] <= str(s)[:10]][:25] if str(q) >= "2022Q2" else []; e = min(q.end_time.normalize(), pd.Timestamp("2024-12-31")); out["dead in the quarter"][str(q)] = {p: str(X[p].index[-1])[:10] for p in r[:25] if X[p].index[-1] < e}
        print(q, " ".join(p[:-4] for p in r[:25]), "| dead:", out["dead in the quarter"][str(q)], "| b", len(out["b"][str(q)]), flush=True)
    out["coins in a"] = len({p for v in out["a"].values() for p in v}); print(out["coins in a"]); (Path(__file__).with_suffix(".json")).write_text(json.dumps(out, indent=0) + "\n")
