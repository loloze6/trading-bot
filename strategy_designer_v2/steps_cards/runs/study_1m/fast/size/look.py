"""What carries the calm-break results of states.py: sides, coins, days. A reading of results already counted, no new variant.   VENV_PYTHON look.py"""
import numpy as np, pandas as pd, states, fast
K = [k for k in states.J if k.endswith("calm")]; r, D, T = states.run({k: states.J[k] for k in K})
for k in K:
    d, t = D[k], T[k]; c = t.groupby("coin").net.agg(["sum", "size"]); s = d.sort_values(ascending=False); q = t.groupby(t.t.dt.to_period("Q")).net.sum()
    print(k, "| net L,S", r[k]["longs, shorts: after costs, bps"], "| x2 cost", r[k]["at double cost, sharpe"], "| total %", round(100 * d.sum()), "| best 5, 10, 20 days %", *(round(100 * s[:n].sum()) for n in (5, 10, 20)), "worst 20", round(100 * s[-20:].sum()), "| coins up", int((c["sum"] > 0).sum()), "of", len(c), "| quarters up", int((q > 0).sum()), "of", len(q), "| days in", int((d != 0).sum()))
A = [k for k in K if not k.startswith("open")]; m = sum(D[k] for k in A) / 4; print("the four A together, a quarter each: sharpe", fast.sh(m), "t", round(m.mean() / m.std() * len(m) ** .5, 2), {y: fast.sh(v) for y, v in m.groupby(m.index.year)}); print(pd.DataFrame(D)[K].corr().round(2).to_string()); print("best days:", {str(i.date()): round(100 * v, 1) for i, v in m.sort_values()[::-1][:12].items()})
t = T["range hold 72h follow calm"]; print("coins bet the same day, mean", round(t.groupby(t.t.dt.normalize()).size().mean(), 1), "| distinct days with an entry", t.t.dt.normalize().nunique())
