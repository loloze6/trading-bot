"""How likely is a truly useful filter to pass the mark? NOT a filter: it looks at the bets' own gains, on purpose, to make sayings of a chosen skill.   VENV_PYTHON filter/power.py -> tables/power.json, .md
For each skill (link between what is said and the gain, over the bets of 2022-24): 0, 0.05 (about what our models have: 0.02 to 0.05), 0.10, 0.15, 0.20; 60 draws each. Said = skill x gain + noise; half of the noise is common to all bets of the same day, since real models read
the market. Same sizing rule (2 x rank, here among all bets of 2022-24), same mark. Shown: the middle change of Sharpe, on time and late, how often each condition and the whole mark is met.
WRITTEN BEFORE: nothing is chosen on it. EXPECTED: at 0.05 passing 1 time in 10, at 0.10 1 in 3, at 0.20 nearly always.
Why this can't leak: it is not usable live and is never compared with a variant as a rival; days to 2024-12-31 only."""
import json, sys
from multiprocessing import get_context
import numpy as np, pandas as pd
import filter as F, bets as B, fast
YS = (2022, 2023, 2024)
def prep():
    global b, u, y, day, S, L0
    x, b, C = F.data(); u = b.index[(b.known >= F.A) & b.y.notna()]; y = ((b.y[u] - b.y[u].mean()) / b.y[u].std()).to_numpy(); day = pd.factorize(b.known[u])[0]; S = []
    for z in (x, F.late(x, C)):
        z = z[z.day.between(F.A, F.Z)]; v = ((z.gross - z.turn * B.COST - z.held * z.fund) * z.w / z.day.map(z.groupby("day").coin.nunique())).to_numpy(); d = pd.factorize(z.day, sort=True); S.append((v, d[0], pd.DatetimeIndex(d[1]), z.bet.to_numpy()))
    L0 = [shs(k, None) for k in (0, 1)]
def shs(k, m): v, d, t, i = S[k]; w = v if m is None else v * np.where(i >= 0, m[np.maximum(i, 0)], 1.); s = pd.Series(np.bincount(d, w, len(t)), t); return [fast.sh(s), *[fast.sh(s[str(q)]) for q in YS]]
def draw(a):
    r, seed = a; g = np.random.default_rng(seed); e = (g.standard_normal(day.max() + 1)[day] + g.standard_normal(len(y))) / 2 ** .5; p = r * y + (1 - r * r) ** .5 * e; m = np.ones(int(b.index.max()) + 1); m[u] = 2 * pd.Series(p).rank(pct=True).to_numpy(); o, l = np.subtract(shs(0, m), L0[0]), np.subtract(shs(1, m), L0[1])
    return r, float(np.corrcoef(p, y)[0, 1]), o[0], l[0], o[0] >= .2, bool((o[1:] >= 0).all()), l[0] >= .1
if __name__ == "__main__":
    prep(); print("the bot, on time and late, all and by year:", L0)
    with get_context("fork").Pool(4) as p: R = pd.DataFrame(p.map(draw, [(r, 1000 * i + s) for i, r in enumerate((0, .05, .1, .15, .2)) for s in range(60)]), columns=["skill", "link", "more", "late", "a", "years", "c"])
    R["pass"] = R.a & R.years & R.c; o = R.groupby("skill").agg(link=("link", "median"), more=("more", "median"), low=("more", lambda v: v.quantile(.1)), high=("more", lambda v: v.quantile(.9)), late=("late", "median"), a=("a", "mean"), years=("years", "mean"), c=("c", "mean"), passes=("pass", "mean")).round(2)
    t = "| Skill (link with the gain) | Sharpe more, middle draw (1 in 10 under, over) | one bar late | +0.2 met, of 100 | no year worse, of 100 | late +0.1 met, of 100 | whole mark passed, of 100 |\n|---|---|---|---|---|---|---|\n" + "\n".join(f"| {k} | {v.more:+.2f} ({v.low:+.2f}, {v.high:+.2f}) | {v.late:+.2f} | {100 * v.a:.0f} | {100 * v.years:.0f} | {100 * v.c:.0f} | {100 * v.passes:.0f} |" for k, v in o.iterrows()) + "\n"
    (F.OUT / "power.md").write_text(t); (F.OUT / "power.json").write_text(json.dumps(o.reset_index().to_dict("records"), indent=1) + "\n"); print(t)
