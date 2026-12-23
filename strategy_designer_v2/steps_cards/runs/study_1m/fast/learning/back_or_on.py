"""Which of the candidate's trades wait for the price to COME BACK and which FOLLOW it? A reading for direction 5; nothing is chosen on it.   VENV_PYTHON back_or_on.py -> tables/back_or_on.md
WRITTEN BEFORE. A trade is BACK if its way is opposite to the coin's move over the last 4 hours at entry, ON if the same (also shown with the last 1 and 24 hours). Then: how many, gain a trade before and
after costs, hours held, and the coin's average move in the trade's way in the 1st, 2nd, 3rd, 4th hour after entry. A resting order suits a trade whose price first goes against it or stands still.
Binance's closes, 2018-04 to 2021-12. Why this can't leak: the class uses closes up to the entry; the rest is a reading of the past."""
import numpy as np, pandas as pd
import signals as S, walk as W, fast
X, b = S.build(fast.COINS); C = b["close"].where(b["age"] >= 2160)["2018-04-01":]; z = pd.read_pickle(S.CACHE / "said_trees_4h_real.pkl"); P = W.rule((z["size"] * z["way"] * b["s"] * 2).where(b["age"] >= 2160)).reindex(C.index); L = np.log(b["close"]); R = []
for c in C:
    p, l = P[c].to_numpy(), L[c].reindex(C.index).to_numpy(); full = L[c]; past = {n: (full - full.shift(n)).reindex(C.index).to_numpy() for n in (1, 4, 24)}; i = np.flatnonzero((p != 0) & (p != np.r_[0, p[:-1]])); e = [next((k for k in range(j + 1, len(p)) if p[k] != p[j]), len(p) - 1) for j in i]
    for j, k in zip(i, e): R.append({"way": p[j], "g": p[j] * (l[k] - l[j]), "hours": k - j, **{f"p{n}": p[j] * past[n][j] for n in past}, **{f"h{q}": p[j] * (l[j + q] - l[j + q - 1]) if j + q < len(l) else np.nan for q in (1, 2, 3, 4)}})
T = pd.DataFrame(R); bps = lambda x: round(1e4 * float(x.mean()), 1); rows = []
for n in (1, 4, 24):
    for nm, m in (("back", T[f"p{n}"] < 0), ("on", T[f"p{n}"] > 0)): q = T[m]; rows.append([f"{n} h", nm, round(100 * len(q) / len(T)), bps(q.g), round(bps(q.g) - 19, 1), round(100 * (q.g - 19e-4).clip(lower=None).sum() / (T.g - 19e-4).sum()), round(100 * (q.way > 0).mean()), round(q.hours.mean(), 1), *[bps(q[f"h{k}"]) for k in (1, 2, 3, 4)]])
head = ["Past move over", "Trade", "of 100 trades", "gain a trade, bps", "after 19 bps", "of 100 of all the gain", "longs, of 100", "hours held", "1st hour, bps", "2nd", "3rd", "4th"]; t = f"{len(T)} trades\n\n| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"; (W.RES / "back_or_on.md").write_text(t); print(t)
