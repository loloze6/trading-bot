"""Lead 1: what the portfolio returns at each account size, after the fee, the order book's cost of each order's own size, and funding.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/capacity.py
Rules (2026-12-23, before the result):
- Two portfolios: the replay without hindsight of v28 (2018-09 to 2026-08) and v28 itself (its own research years). 25 research coins, spot prices.
- An account A is split equally over the coins of the day. A coin-day's trade = share traded x size x A / coins, sent as ONE order at the
  prices of the public book (depth.jsonl: whole book, median of the samples, both sides), or in 6 parts between which the book refills.
  Past the book's last size measured: the cost grows with the square root of the size. Fee 5 bps (taker). Opposite trades of two strategies
  are not netted (the bot nets them): a little too costly.
- Funding: Kraken's rate where on file, else Binance's, else 0.0237 % a day (live_preparation/01_funding_check.md), on the net position.
- Whole units are not rounded here (small accounts: test 3 does it at 538 USD).
- Every line at its own size giving a 20 % worst fall over its days, so lines are compared at equal risk; and the size of the first line kept.
Today's book is applied to every year: the question is what 2027 would charge, not what 2018 did.
Why this can't leak: positions and trades are the records'; costs and funding are charged after the fact."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import v28_days, replay_days, cross_section as cs
ACC = [1000, 3000, 10000, 100000, 300000, 1000000, 3000000, 10000000]; FEE = 5.0
SIZES = np.array([25, 100, 250, 1000, 2500, 10000, 25000, 100000, 250000, 1000000.])

def depth(first=None):
    """`first`: only the first N rounds of samples (the file grows; a published table names its N)."""
    d = [json.loads(l) for l in (HERE / "depth.jsonl").open()]; keep = sorted({r["t"][:16] for r in d if "bps" in r})[:first]; d = [r for r in d if r["t"][:16] in keep]; d = [r for r in d if "bps" in r]
    x = pd.DataFrame([r["bps"] for r in d], index=[r["coin"] for r in d], dtype=float)
    return x.groupby(level=0).apply(lambda g: g.median().where(g.notna().mean() >= .5)), len({r["t"][:16] for r in d})

def impact(usd, coins, D):
    """bps beyond the middle price of an order of `usd` on each coin."""
    out = np.zeros(len(usd))
    for c in np.unique(coins):
        y = D.loc[c].to_numpy(float); ok = ~np.isnan(y); m = coins == c; q = usd[m]
        v = np.interp(np.log(np.maximum(q, 25)), np.log(SIZES[ok]), y[ok]); last = SIZES[ok][-1]
        out[m] = np.where(q > last, y[ok][-1] * np.sqrt(np.maximum(q, 1) / last), v)
    return out

def frame(which):
    if which == "replay": x = replay_days.load().copy()
    else:
        v = v28_days.load("v28"); w = v["w"][v["R"].columns]; x = pd.DataFrame({"r": (v["R"] * w).sum(axis=1, min_count=1), "p": (v["P"] * w).sum(axis=1), "t": (v["T"].where(v["R"].notna(), 0) * w).sum(axis=1)}).dropna(subset=["r"])
    x["coin"] = x.index.get_level_values("coin").str[:-3]; x["n"] = x.groupby(level="day").r.transform("size")
    import backtest as bt
    x["gross"] = x.r + x.t * x.coin.map({c: bt.engine_cost(c) for c in x.coin.unique()})
    days = x.index.get_level_values("day"); idx = pd.date_range(days.min(), days.max())
    F = cs.funding(idx, sorted(x.coin.unique())).stack().rename("f"); F.index.names = ["day", "coin"]
    key = pd.MultiIndex.from_arrays([days, x.coin]); f = F.reindex(key).to_numpy()
    x["f"] = np.where(np.isnan(f), 0.000237, f); x["f_known"] = ~np.isnan(f); return x

def daily(x, acc, size, D, parts=1, fund=True, bps=None):
    cost = (FEE + impact((x.t * size * acc / x.n).to_numpy() / parts, x.coin.to_numpy(), D)) if bps is None else bps
    return ((x.gross - x.t * cost / 1e4 - (x.p * x.f if fund else 0)) * size).groupby(level="day").mean()

def fall(d): e = (1 + d).cumprod(); return float(1 - (e / e.cummax().clip(lower=1)).min())

def at20(fn):
    lo, hi = 0.0, 40.0
    for _ in range(22):
        m = (lo + hi) / 2
        if fall(fn(m)) < .2: lo = m
        else: hi = m
    return lo

def show(d):
    y = lambda z: round(100 * ((1 + z).prod() ** (365 / len(z)) - 1), 1)
    return {"yearly": y(d), "from 2022": y(d["2022":]), "from 2025": y(d["2025":]), "sharpe": round(d.mean() / d.std() * 365 ** .5, 2), "sharpe 2022": round(d["2022":].mean() / d["2022":].std() * 365 ** .5, 2), "fall": round(100 * fall(d), 1)}

if __name__ == "__main__":
    D, rounds = depth(); print("book samples", rounds); out = {"book_samples": rounds}
    for which in ("replay", "v28"):
        x = frame(which); print("==", which, "coin-days", len(x), "funding on file", round(float(x.f_known.mean()), 2), "| money traded a day, share of account at size 1:", round(float(((x.t / x.n).groupby(level='day').sum()).mean()), 4))
        for name, kw in (("engine costs, no funding", None), ("9.5 bps, no funding", dict(bps=9.5, fund=False)), ("9.5 bps, funding", dict(bps=9.5))):
            fn = (lambda s: (x.r * s).groupby(level="day").mean()) if kw is None else (lambda s: daily(x, 0, s, D, **kw))
            s = at20(fn); out[f"{which} {name}"] = {"size": round(s, 2), **show(fn(s))}; print(name, out[f"{which} {name}"])
        base = at20(lambda s: daily(x, 1000, s, D))
        for a in ACC:
            for parts in (1, 6):
                s = at20(lambda s: daily(x, a, s, D, parts)); r = show(daily(x, a, s, D, parts)); q = (x.t * s * a / x.n); q = q[q > 0]
                r |= {"size": round(s, 2), "usual order": round(float(q.median())), "bps": round(float((FEE + impact((q / parts).to_numpy(), x.coin.loc[q.index].to_numpy(), D)) @ q.to_numpy() / q.sum()), 1), "at the first line's size": show(daily(x, a, base, D, parts))["yearly"]}
                out[f"{which} {a} parts{parts}"] = r; print(a, "one order" if parts == 1 else "six parts", r)
    (HERE / "capacity.json").write_text(json.dumps(out, indent=1) + "\n")
