"""Why does a link of 0.05 with the bets' gains bring nothing here, when power.py says the same link, spread evenly, brings +0.4? A reading of the six variants already run; nothing is taught, sized or chosen.   VENV_PYTHON filter/where.py -> tables/where.md
Link (x100) between the size given and the bet's gain in usual spreads, bets of 2022-24:
 all bets | the same, each bet counted by the money it moves (weight x its strategy's usual spread, squared) | inside a strategy (both taken against the strategy's mean of the bets) | between strategies (their means, counted by bets) | inside a day (against the day's mean) | by speed 1d, 4h, 1h
WRITTEN BEFORE, the two readings I look for: (1) the link is on bets that move little money; (2) it is between strategies, whose weights the bot already sets, and not inside them.
Why this can't leak: days to 2024-12-31; no size is changed."""
import numpy as np, pandas as pd
import filter as F, bets as B
x, b, C = F.data(); b["u"] = b.net / b.y.replace(0, np.nan); b = b[(b.known >= F.A) & b.y.notna()]; b["u"] = b.u.abs().fillna(b.groupby("strategy").u.transform("median").abs()); big = (b.w * b.u).fillna(0) ** 2; rows = []
def link(p, q, w=None): w = np.ones(len(p)) if w is None else np.asarray(w, float); p, q = np.asarray(p, float), np.asarray(q, float); a, c = np.average(p, weights=w), np.average(q, weights=w); return round(100 * float(np.average((p - a) * (q - c), weights=w) / (np.average((p - a) ** 2, weights=w) * np.average((q - c) ** 2, weights=w)) ** .5), 1)
for v in F.VAR:
    m = pd.read_pickle(B.CACHE / f"sizes_{v.replace(' ', '_')}.pkl").reindex(b.index); s, d = b.strategy, b.known; g = pd.DataFrame({"m": m, "y": b.y}).groupby(s).agg(["mean", "size"]); r = [v, link(m, b.y), link(m, b.y, big), link(m - m.groupby(s).transform("mean"), b.y - b.y.groupby(s).transform("mean")), link(g["m", "mean"], g["y", "mean"], g["m", "size"]), link(m - m.groupby(d).transform("mean"), b.y - b.y.groupby(d).transform("mean"))]
    rows.append(r + [link(m[b.bar == k], b.y[b.bar == k]) for k in ("1d", "4h", "1h")])
o = big.sort_values(ascending=False); half = int((o.cumsum() / o.sum() < .5).sum()) + 1; h = ["Variant", "all", "by money moved", "inside a strategy", "between strategies", "inside a day", "1d", "4h", "1h"]
t = "| " + " | ".join(h) + " |\n|" + "---|" * len(h) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + f"\n\nBets {len(b)}. Half of the money moved (squared) comes from the {100 * half / len(b):.1f} % largest. Mean gain in usual spreads x100 by speed: { {k: round(100 * float(q), 1) for k, q in b.groupby('bar').y.mean().items()} }\n"; (F.OUT / "where.md").write_text(t); print(t)
# Second reading, added after the first (both explanations written above were wrong; the link nearly vanishes inside a day): do the sizes raise the gain AND the swing together?
rows = []; a = F.daily(x, None)[F.A:F.Z]
for v in F.VAR:
    m = pd.read_pickle(B.CACHE / f"sizes_{v.replace(' ', '_')}.pkl"); f = F.daily(x, m)[F.A:F.Z]; k = m.reindex(b.index); z = pd.DataFrame({"p": (k - k.mean()) / k.std() * (b.y - b.y.mean()) / b.y.std(), "w": b.known.dt.to_period("W")}).groupby("w").p.sum(); rows.append([v, f"{100 * (f.mean() / a.mean() - 1):+.0f} %", f"{100 * (f.std() / a.std() - 1):+.0f} %", round(float(z.mean() / z.std() * len(z) ** .5), 1)])
t = "\n| Variant | average gain a day, against the bot | daily swing, against the bot | t of the link, bets of a week taken as one |\n|---|---|---|---|\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"; (F.OUT / "where.md").open("a").write(t); print(t)
