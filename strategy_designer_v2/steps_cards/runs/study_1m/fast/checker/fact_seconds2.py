"""C17, first line, on CRV and ETH from my own books (fact_seconds.py): when Binance's middle has moved X bps inside 30 s, how much of it has Kraken's middle done at once, 0.5, 1, 2, 5 s later? Every such move of the windows (one a minute), not a draw.
  CACHE=DIR VENV_PYTHON -W ignore fact_seconds2.py CRV ETH   -> fact_seconds2.json
Share = Kraken's move from its price of 30 s before the end of the move, over Binance's move. HOLDS if the middle share after 0.5 s is over 80 of 100.     Why this can't leak: a measure of past prices; the move is dated by its end."""
import json, sys; from multiprocessing import Pool; from pathlib import Path
import numpy as np, pandas as pd
from fact_seconds import D, at, book, mid_bn
def one(f):
    x = pd.read_pickle(f); B, _ = book(x); tk = B[:, 0]; km = np.log((B[:, 1] + B[:, 3]) / 2); tb, bm = mid_bn(x["binance"]); bm = np.log(bm); o = []
    for X in (5, 10, 20):
        last = 0
        for i in np.flatnonzero((tb >= x["start"] - 30000) & (tb < x["b"] - 5000)):
            t = tb[i]
            if t - last < 60000: continue
            m = bm[i] - bm[max(at(tb, t - 30000), 0)]
            if abs(m) * 1e4 >= X and at(tk, t - 30000) >= 0: last = t; o.append((X, f.stem[-10:-6], *[100 * (km[at(tk, t + 1000 * d)] - km[at(tk, t - 30000)]) / m for d in (0, .5, 1, 2, 5)]))
    return o
if __name__ == "__main__":
    O = {}
    for c in sys.argv[1:]:
        with Pool(4) as p: R = pd.DataFrame([r for v in p.map(one, sorted(D.glob(f"{c}_*.pkl")), chunksize=1) for r in v], columns=["X", "y", "0 s", "0.5 s", "1 s", "2 s", "5 s"])
        O[c] = {int(X): {"moves": len(g), "middle share, of 100": g[["0 s", "0.5 s", "1 s", "2 s", "5 s"]].median().round().to_dict(), "slowest tenth at 2 s": round(float(g["2 s"].quantile(.1)))} for X, g in R.groupby("X")}; print(c, json.dumps(O[c]))
    Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
