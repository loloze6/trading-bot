"""Direction 21, part 4: raw files for the check of the partial table: daily bars (perpetual, spot before it) with base volume, and Binance's funding, for every coin of the lists.
  CACHE=DIR VENV_PYTHON moving_fetch.py LISTS.json    -> CACHE/mv/{p,s,f}_COIN.pkl
Why this can't leak: finished days; nothing after 2024-12 is asked for; the 4 final coins are on no list (asserted)."""
import io, json, os, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import fetch_all_15m as A
D = Path(os.environ["CACHE"]) / "mv"; D.mkdir(exist_ok=True); V = "https://data.binance.vision/"
OURS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE 1000PEPE".split()
def rows(k, cols): z = zipfile.ZipFile(io.BytesIO(A.get(V + k))); x = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()][cols].astype(float); return x
def bars(kind, s, first=None):
    ks = [k for k in A.ls(f"data/{kind}/monthly/klines/{s}/1d/", "Key") if k.endswith(".zip") and k[-11:-4] <= "2024-12"]
    if not ks: return None
    x = pd.concat([rows(k, [0, 1, 2, 3, 4, 5, 7, 8]) for k in ks]).set_axis(["t", "open", "high", "low", "close", "volume", "dollars", "trades"], axis=1); gone = pd.date_range(pd.to_datetime(x.t.min(), unit="ms"), pd.to_datetime(x.t.max(), unit="ms")).difference(pd.to_datetime(x.t, unit="ms")); add = []
    for d in gone if kind.startswith("fut") else []:
        try: add.append(rows(f"data/{kind}/daily/klines/{s}/1d/{s}-1d-{d:%Y-%m-%d}.zip", [0, 1, 2, 3, 4, 5, 7, 8]).set_axis(x.columns, axis=1))
        except RuntimeError: pass
    x = pd.concat([x] + add); x.index = pd.to_datetime(x.t, unit="ms"); x = x[~x.index.duplicated()].sort_index().drop(columns="t"); return x[x.trades > 0]
def coin(c):
    m = 1000 if c.startswith("1000") and c != "1000SATS" else 1; s = c[4:] if m == 1000 else c
    for tag, f in (("p", lambda: bars("futures/um", c + "USDT")), ("s", lambda: bars("spot", s + "USDT"))):
        p = D / f"{tag}_{c}.pkl"
        if p.exists(): continue
        x = f()
        if tag == "s" and x is not None: x[["open", "high", "low", "close"]] *= m; x["volume"] /= m
        pd.to_pickle(x, p)
    p = D / f"f_{c}.pkl"
    if not p.exists():
        ks = [k for k in A.ls(f"data/futures/um/monthly/fundingRate/{c}USDT/", "Key") if k.endswith(".zip") and k[-11:-4] <= "2024-12"]; x = pd.concat([rows(k, [0, 2]) for k in ks]) if ks else pd.DataFrame({0: [], 2: []}); g = pd.Series(x[2].to_numpy(), pd.to_datetime(x[0], unit="ms")); pd.to_pickle(g.groupby(g.index.floor("D")).sum(), p)
if __name__ == "__main__":
    L = json.loads(Path(sys.argv[1]).read_text()); N = sorted({p[:-4] for k in "ab" for v in L[k].values() for p in v} | set(OURS)); assert not {"ICP", "CVX", "QNT", "MANA"} & set(N)
    with ThreadPoolExecutor(12) as ex: list(ex.map(coin, N))
    print(len(N), "coins")
