"""Dig 14: the spread shown and the trades that hit each side of Kraken's book, a day.   VENV_PYTHON quote/flow.py -> quote/flow.md
On the windows of quote.py whose book is proven: half the spread (each 100 ms, middle), what is shown at the best price (USD, middle), trades on each side and their dollars, per day = calm days 0.8, agitated 0.2, x 24 / hours seen; and how a round's money splits: before fees, fees. A description of the past; nothing is chosen on it, so nothing can leak."""
import sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "follow")); import data as D
W = {"agitated": .2, "calm": .8}
def one(a):
    c, q = a; B, X, *_ = D.load(D.D / f"win_{c}_{q['day']}.pkl.gz"); s = D.ms(f"{q['day']} {q['start']}"); z = s + D.LONG.get(c, 60) * 60000; i = np.searchsorted(B[:, 0], np.arange(s, z, 100.), side="right") - 1; i = i[i >= 0]; m = (B[:, 1] + B[:, 3]) / 2; T = [t for t in X["trades"] if s <= t[0] < z]
    return {"coin": c, "day": q["day"], "kind": q["kind"], "hours": (z - s) / 3.6e6, "half": np.median(1e4 * (B[i, 3] - B[i, 1]) / 2 / m[i]), "shown": np.median(np.r_[B[i, 1] * B[i, 2], B[i, 3] * B[i, 4]]), **{f"{n} {w}": sum(1 if w == "trades" else t[1] * t[2] for t in T if t[3] == k) for k, n in ((1, "buyers'"), (-1, "sellers'")) for w in ("trades", "USD")}}
if __name__ == "__main__":
    ok = pd.read_csv(D.HERE / "proof.csv").set_index(["coin", "day"]).ok
    with Pool(4) as p: R = pd.DataFrame(p.map(one, [(c, q) for c in D.COINS for q in D.PLAN if ok.get((c, q["day"]), False)]))
    r = pd.read_csv(D.D / "quote_rounds.csv.gz", dtype={"r": str}); r = r[(r.H == 6) & (r.r == "1") & (r.x == 0)]; r["fee"] = np.where(r.waited == 1, 4, 7); O = []
    for c in D.COINS:
        g = R[R.coin == c]; day = lambda col: sum(w * 24 * g[g.kind == k][col].sum() / g[g.kind == k].hours.sum() for k, w in W.items()); q = r[r.coin == c]; O.append({"coin": c, "half spread, bps": round(g.half.median(), 2), "shown at the best price, USD": round(g.shown.median()), **{f"{n} side: trades a day; USD": f"{day(n + ' trades'):,.0f}; {day(n + ' USD'):,.0f}" for n in ("buyers'", "sellers'")}, "a round before fees, bps (plain average)": round((q.gain + q.fee).mean(), 1), "its fees": round(q.fee.mean(), 1), "rounds": len(q)})
    O = pd.DataFrame(O); T = "Trades that hit the waiting buyers' and the waiting sellers' side\n\n| " + " | ".join(O.columns) + " |\n|" + "---|" * O.shape[1] + "\n" + "\n".join("| " + " | ".join(map(str, v)) + " |" for v in O.itertuples(index=False)) + "\n"; (HERE / "flow.md").write_text(T); print(T)
