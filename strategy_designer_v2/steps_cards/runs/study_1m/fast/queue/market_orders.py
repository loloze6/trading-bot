"""How far may a market order go on Kraken Futures? From the public history already fetched: orders of type Market, others' orders, none of ours. No cost of a strategy.   VENV_PYTHON queue/market_orders.py -> queue/market_orders.json
Why: Kraken's page says `mkt` has "1% price protection" and does not say from which price. Seen first by hand on 2026-12-24, then written here: a reading, no test.
Distances in %, in the direction that costs the one who sends. mark = the mark price's minute candle at that time (its close: up to a minute off, which matters in a crash)."""
import gzip, json, pickle
from multiprocessing import Pool
import numpy as np, pandas as pd, replay as R
def look(f):
    X = pickle.load(gzip.open(f)); R.market(X); B, _ = R.book(X); bt = B[:, 0]; mk = pd.Series(dict(X["mark"])).sort_index(); got, out = {}, []
    for t, p, q, s, u, v in X["trades"]: got.setdefault(v, []).append((p, q))
    for r in X["orders"]:
        if r[5] != "Market" or r[2] not in ("OrderPlaced", "OrderRejected") or r[6] is None: continue
        i, w = np.searchsorted(bt, r[0]) - 1, mk.index.searchsorted(r[0], side="right") - 1
        if i < 0 or w < 0: continue
        s, best, M, g = r[4], B[i, 3] if r[4] > 0 else B[i, 1], mk.iloc[w], got.get(r[3]); out.append((X["job"]["hour"], X["job"]["coin"], r[3], s * (r[6] / best - 1) * 100, s * (r[6] / M - 1) * 100, s * (best / M - 1) * 100, s * (sum(p * q for p, q in g) / sum(q for _, q in g) / M - 1) * 100 if g else np.nan, r[12]))
    return pd.DataFrame(out, columns=["hour", "coin", "uid", "limit_best", "limit_mark", "best_mark", "paid_mark", "error"])
if __name__ == "__main__":
    with Pool(4) as p: A = pd.concat(p.map(look, sorted(R.D.glob("*.pkl.gz"))), ignore_index=True)
    c = A.hour == "2025-10-10 22:00:00"; N, K = A[~c], A[c]; f = K.dropna(subset=["paid_mark"]).drop_duplicates("uid"); z = K[K.error == "price_collar"]
    o = {"ordinary hours: market orders": len(N), "their limit within 0.02 of 1.00 % from the BEST price of the other side, of 100": round(100 * float((abs(N.limit_best - 1) < .02).mean())), "within 0.02 of 1.00 % from the mark, of 100": round(100 * float((abs(N.limit_mark - 1) < .02).mean())), "paid, % from the mark: middle, 99 of 100 under": [round(float(N.paid_mark.quantile(q)), 2) for q in (.5, .99)],
         "crash hour: market orders": len(K), "filled, wholly or partly": len(f), "of them, paid over 2, 5, 10, 15 % from the mark": [int((f.paid_mark > k).sum()) for k in (2, 5, 10, 15)], "the dearest filled, % from the mark": round(float(f.paid_mark.max()), 1), "refused by price_collar": len(z), "limit from the mark of those refused: least, middle": [round(float(z.limit_mark.quantile(q)), 1) for q in (0, .5)], "limit from the mark of those NOT refused by it: most": round(float(K[K.error != "price_collar"].limit_mark.max()), 1), "by coin: filled, over 5 % from the mark": {k: [len(v), int((v.paid_mark > 5).sum())] for k, v in f.groupby("coin")}}
    (R.HERE / "market_orders.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
