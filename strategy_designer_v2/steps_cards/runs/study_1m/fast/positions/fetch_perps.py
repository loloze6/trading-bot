"""Hourly bars and funding of every dollar perpetual Binance listed, the dead ones included, 2021-06 to 2024-12 (rule 18: nothing later is asked for). Public archive.
  /root/venv/bin/python positions/fetch_perps.py   -> /root/pos_data/perps.pkl: {close, value, funding} (hour x pair), a bar stamped by its start
Why this can't leak: a bar holds its own hour; pairs are there whatever became of them; the 4 final coins are left out."""
import io, re, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "events")); import prices as P
from fetch_binance_daily import ls
F = Path("/root/pos_data/perps.pkl"); NEVER = {"ICPUSDT", "CVXUSDT", "QNTUSDT", "MANAUSDT"}; EX = ThreadPoolExecutor(32)
def table(k, cols):
    b = P._z(f"https://data.binance.vision/{k}"); assert b, k; z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=cols, low_memory=False); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).values
def keys(p, kind, q=""): return [k for k in ls(f"data/futures/um/monthly/{kind}/{p}/{q}") if k.endswith(".zip") and "2021-06" <= k[-11:-4] <= "2024-12"]
if __name__ == "__main__":
    L = [p.split("/")[-2] for p in ls("data/futures/um/monthly/klines/", "/")]; L = [p for p in L if re.fullmatch(r"[A-Z0-9]+USDT", p) and p not in NEVER]
    K = {p: k for p, k in zip(L, EX.map(lambda p: keys(p, "klines", "1h/"), L)) if k}; R = dict(zip(K, EX.map(lambda p: keys(p, "fundingRate"), K))); print(len(K), "pairs", sum(map(len, K.values())), "months", flush=True)
    jobs = [(p, "k", k) for p in K for k in K[p]] + [(p, "f", k) for p in K for k in R[p]]; got = list(EX.map(lambda j: table(j[2], [0, 4, 7] if j[1] == "k" else [0, 2]), jobs)); out = {}
    for n, kind, col in (("close", "k", 1), ("value", "k", 2), ("funding", "f", 1)):
        S = {}
        for (p, q, _), a in zip(jobs, got):
            if q == kind: S.setdefault(p, []).append(a)
        out[n] = pd.DataFrame({p: (lambda a: pd.Series(a[:, col], index=pd.to_datetime(a[:, 0].astype("int64"), unit="ms").floor("h")).groupby(level=0).last())(np.concatenate(x)) for p, x in S.items()}).sort_index()
        assert out[n].index[-1] < pd.Timestamp("2025-01-01"); print(n, out[n].shape, out[n].index[0], out[n].index[-1], flush=True)
    P.save(F, lambda t: pd.to_pickle(out, t))
