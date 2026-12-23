"""The short bets on coins that had a perpetual at entry: second rule of RUN.md.
  /root/venv/bin/python -W ignore events/shortable.py    -> events/results/shortable.json, trades_shortable.csv.gz
Prices: 5-minute opens of the Binance dollar perpetual (first bar starting at or after the time); funding: Binance's own rates paid between entry and exit (a short receives a positive one).
Why this can't leak: the perpetual must have traded for an hour before the entry; prices are the first at or after each time; nothing after 2021-12-31 is asked for."""
import io, json, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import prices as P, study as S
from fetch_binance_daily import ls
M, H, DAY = S.M, S.H, S.DAY; F = P.D / "perp"; F.mkdir(exist_ok=True)
def read(k, cols):
    b = P._z(f"https://data.binance.vision/{k}")
    assert b, k     # listed by the archive, so it must be there
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None, usecols=cols); return d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float).values
def perp(c):
    """(first bar's ms, bars [ms, open], funding [ms, rate]) of a coin's dollar perpetual to 2021-12; None if it had none."""
    f = F / f"{c}.npz"
    if not f.exists():
        g = lambda kind, q, cols: [read(k, cols) for k in ls(f"data/futures/um/monthly/{kind}/{c}USDT/{q}") if k.endswith(".zip") and k[-11:-4] <= "2021-12"]
        b, r = g("klines", "5m/", [0, 1]), g("fundingRate", "", [0, 2]); P.save(f, np.savez_compressed, b=np.concatenate(b) if b else np.zeros((0, 2)), r=np.concatenate(r) if r else np.zeros((0, 2)))
    z = np.load(f); b, r = z["b"], z["r"]; return None if not len(b) else (b[np.argsort(b[:, 0])], r[np.argsort(r[:, 0])] if len(r) else r)
def trade(c, a, z):
    x = perp(c)
    if x is None or z >= P.LAST: return None
    b, r = x
    if b[0, 0] > a - H: return None
    i, j = np.searchsorted(b[:, 0], (a, z))
    if j >= len(b) or b[i, 0] - a > 15 * M or b[j, 0] - z > 2 * H: return None
    paid = r[(r[:, 0] > a) & (r[:, 0] <= z), 1].sum() if len(r) else 0.0; return -(b[j, 1] / b[i, 1] - 1) + paid, paid, float(b[i:j + 1, 1].max() / b[i, 1] - 1)
BETS = {"2 open on Binance": (61 * M, 72), "2b open, no price elsewhere": (61 * M, 72), "4 futures, a day after": (M, 72), "6 delist": (M, 24), "10 open on Upbit": (61 * M, 24)}
if __name__ == "__main__":
    T = pd.read_csv(S.OUT / "trades_notices.csv.gz"); T = T[T.kind.isin(BETS)]
    with ThreadPoolExecutor(16) as ex: list(ex.map(perp, sorted(set(T.coin))))
    R, out = [], {}
    for r in T.itertuples():
        e, h = BETS[r.kind]
        for late in (0, 1):
            a = r.t + e + late * H; x = trade(r.coin, a, a + h * H); y = trade("BTC", a, a + h * H) if x else None
            if x: R.append((r.kind, r.coin, r.t, late, x[0], x[1], x[2], x[0] - (y[0] if y else np.nan)))
    R = pd.DataFrame(R, columns=["kind", "coin", "t", "late", "gain", "funding", "worst rise", "less BTC"]); R["day"] = R.t // DAY; R.to_csv(S.OUT / "trades_shortable.csv.gz", index=False, float_format="%.6g")
    for k in BETS:
        o = {"cases in the first table": int((T.kind == k).sum())}
        for late in (0, 1):
            q = R[(R.kind == k) & (R.late == late)]
            if not len(q): continue
            g = q.gain; o["as decided" if not late else "an hour late"] = {"cases": len(q), "days": int(q.day.nunique()), "gain before costs, bps": round(1e4 * g.mean()), "middle": round(1e4 * g.median()), "after 9.5 a side": round(1e4 * (g.mean() - 2 * S.COST)), "after 20 a side": round(1e4 * (g.mean() - 2 * S.WIDE)), "of which funding": round(1e4 * q.funding.mean()), "t after costs": S.tstat(g - 2 * S.COST, q.day), "less BTC, t": S.tstat(q["less BTC"] - 2 * S.COST, q.day), "right, of 100": round(100 * (g > 0).mean()), "worst case %": round(100 * g.min()), "without its 3 best": round(1e4 * np.sort(g)[:-3].mean()) if len(g) > 5 else None, "by year": {int(y): [len(v), round(1e4 * v.mean())] for y, v in g.groupby(pd.to_datetime(q.t, unit="ms").dt.year)}}
        out[k] = o; print("\n##", k, json.dumps(o, indent=0).replace("\n", " "))
    (S.OUT / "shortable.json").write_text(json.dumps(out, indent=1) + "\n")
