"""Strategy traits (runs/STRATEGY_TRAITS_RUN.md): for each of v8's 122 candidates, three families of measures on
2016-2021 and on 2022-2026 (loss potential, loss pattern, resistance), and its effect on the live portfolio's Calmar
on each period. Step 1: which measures are stable from one period to the other; step 2: which, read on one period,
tell the effect on the other.
Why this cannot leak: it reads finished records and daily closes; each measure is read on one period only and set
against the effect on the other period.
    VENV traits.py            (writes traits.csv beside it; 4 processes)"""
import sys, json, warnings
from pathlib import Path
from multiprocessing import Pool
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ST = HERE.parents[1]
sys.path[:0] = [str(ST / "common"), str(ST / "reasoning/judge/helper")]
import numpy as np, pandas as pd
CUT = pd.Timestamp("2022-01-01")
PERIODS = {"16_21": lambda s: s[s.index < CUT], "22_26": lambda s: s[s.index >= CUT]}


def traits(s, mk, pf):
    """The measures of one daily return series s (the strategy alone, at the portfolio's multipliers), with the
    market's (mk) and the portfolio's (pf) daily returns on the same days."""
    out = {}
    s = s.dropna()
    if len(s) < 120 or s.std() == 0:
        return out
    eq = (1 + s).cumprod(); dd = 1 - eq / eq.cummax()
    q = s.quantile(0.05)
    out["L1 expected shortfall 5% (mean of worst 5% days)"] = s[s <= q].mean()
    out["L2 worst 20-day loss"] = ((1 + s).rolling(20).apply(np.prod, raw=True) - 1).min()
    out["L3 own worst fall"] = dd.max()
    under = dd > 0
    out["P1 share of days below its last peak"] = under.mean()
    runs = (under != under.shift()).cumsum()[under]
    out["P2 longest stretch below its peak (days)"] = runs.value_counts().max() if len(runs) else 0
    tot = s.sum(); top = s.nlargest(max(1, int(len(s) * 0.05))).sum()
    out["P3 share of profit from best 5% days"] = top / tot if tot > 0 else np.nan
    pos, neg = s[s > 0], s[s < 0]
    out["P4 mean gain / mean loss"] = pos.mean() / -neg.mean() if len(pos) and len(neg) else np.nan
    out["P5 share of winning days (days with a result)"] = len(pos) / (len(pos) + len(neg)) if len(pos) + len(neg) else np.nan
    j = pd.concat([s.rename("s"), mk.rename("m"), pf.rename("p")], axis=1).dropna()
    if len(j) > 60:
        worst_m = j.m <= j.m.quantile(0.10); worst_p = j.p <= j.p.quantile(0.10)
        out["R1 mean return on the market's worst 10% days"] = j.s[worst_m].mean()
        out["R2 mean return on the portfolio's worst 10% days"] = j.s[worst_p].mean()
        dn, up = j.m < 0, j.m > 0
        out["R3 downside capture"] = j.s[dn].mean() / j.m[dn].mean() if dn.any() else np.nan
        out["R4 downside capture / upside capture"] = (out["R3 downside capture"] / (j.s[up].mean() / j.m[up].mean())
                                                         if up.any() and j.s[up].mean() != 0 else np.nan)
    return out


def chunk(keys):
    import portfolio_book as pb, judge as jg
    B = pb.Book(538.0, pb.LIVE)
    held = dict(B.weights)
    for k in keys:
        if k not in B.R.columns:
            jg.join_candidate(B, k)
    mk = pb.closes(B.coins).pct_change(fill_method=None).mean(axis=1)      # the coins' move that day, equal weight
    base = B.daily(held)
    cal = lambda d, f: pb.measures(f(d))["calmar"]
    rows = []
    for k in keys:
        s = B.daily({k: 1.0})
        rest = B.daily({q: v for q, v in held.items() if q != k})            # the portfolio without it: "the others"
        with_k = B.daily({**held, k: held.get(k, 0.1)})
        r = {"key": k, "held": k in held}
        for p, f in PERIODS.items():
            for name, v in traits(f(s), f(mk), f(rest)).items():
                r[f"{p}|{name}"] = v
            r[f"{p}|EFFECT on the portfolio's Calmar"] = (cal(with_k, f) - cal(rest, f))
        rows.append(r)
    return rows


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    cands = json.load(open(ST / "orchestration/combine/portfolios/v8/portfolio.json"))["candidates"]
    parts = [cands[i::4] for i in range(4)]
    with Pool(4) as pool:
        rows = [r for part in pool.map(chunk, parts) for r in part]
    pd.DataFrame(rows).set_index("key").to_csv(HERE / "traits.csv")
    print("done", len(rows))
