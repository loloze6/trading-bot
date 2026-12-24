"""Readings AFTER the table (it was read first): the written answer stays what it is. Why: one hour, 2025-10-10 22:00, the crash, has market costs over 1,000 bps and makes the average.   VENV_PYTHON queue/after.py -> queue/after.md
 1 the same average without that hour; its share of the saving. 2 the middle of the 60 hours' savings, which no single hour moves. 3 with the 19 coin-hours the proof threw away put back. 4 the three readings of a fill against each other, on the same orders (paired): which of direction 5's two was nearer."""
import gzip, sys
from multiprocessing import Pool
import numpy as np, pandas as pd, replay as R
X = "2025-10-10 22:00:00"; L = [("queue", W) for W in R.WAITS] + [("follow, queue", W) for W in R.WAITS]; sv = lambda O, l, W: 5 + O.half.to_numpy() - R.cost(O, l, W)[1]; f = lambda m: f"{m[0]} ± {m[1]}"
def orders(p): return R.one(p)[0]
if __name__ == "__main__":
    O = pd.read_csv(R.HERE / "orders.csv.gz"); N = O[O.hour != X]
    with Pool(4) as p: A = pd.concat(p.map(orders, sorted(R.D.glob("*.pkl.gz"))), ignore_index=True)
    A = A[A.hour != X]; hot = lambda q: q[q.day == "agitated"]; cold = lambda q: q[q.day == "calm"]; rows = []
    for l, W in L:
        h = pd.Series(sv(O, l, W)).groupby(O.hour.to_numpy()).mean(); rows.append([f"{l} {W}", f(R.mean(O, sv(O, l, W))), f(R.mean(N, sv(N, l, W))), f(R.mean(cold(N), sv(cold(N), l, W))), f(R.mean(hot(N), sv(hot(N), l, W))), f"{h.median():.1f}; {int((h > 0).sum())} of {len(h)}", f(R.mean(A, sv(A, l, W)))])
    t = "Saving against the market at once, bps ± error.\n\n| Way, minutes | all (the written line) | without the crash hour | its calm days | its agitated days | middle hour; hours that save | without the crash, thrown-away put back |\n|---|---|---|---|---|---|---|\n" + "\n".join("| " + " | ".join(r) + " |" for r in rows) + "\n\n"
    m = N["hour move"]; t += "Without the crash, `queue` 15: with the last hour " + f(R.mean(N[m > 0], sv(N[m > 0], "queue", 15))) + ", against it " + f(R.mean(N[m < 0], sv(N[m < 0], "queue", 15))) + "; at market at once " + f(R.mean(N, 5 + N.half)) + "\n\nThe same orders, how much each of direction 5's readings says more than the queue does (bps saved), without the crash:\n\n| Way, minutes | `touch` minus queue | `traded` minus queue |\n|---|---|---|\n" + "\n".join(f"| {('stay', 'follow')[k]} {W} | {f(R.mean(N, sv(N, a, W) - sv(N, q, W)))} | {f(R.mean(N, sv(N, b, W) - sv(N, q, W)))} |" for k, (q, a, b) in enumerate((("queue", "touch", "traded"), ("follow, queue", "follow, touch", "follow, traded"))) for W in R.WAITS) + "\n"
    c = O[O.hour == X]; t += f"\nThe crash hour: {len(c)} orders, at market at once, by coin: { {k: round(float(5 + v.half.mean())) for k, v in c.groupby('coin')} } bps. Orders a post-only order would have met: {int((N.refused > 0).sum())} of {len(N)}.\n"; (R.HERE / "after.md").write_text(t); print(t)
