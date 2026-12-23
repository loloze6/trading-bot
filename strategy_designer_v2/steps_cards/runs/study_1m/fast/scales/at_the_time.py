"""Hindsight or size? The same rules on the 25 coins most traded AT THE TIME, ours and the others together.
  VENV_PYTHON at_the_time.py      -> at_the_time.json
Why: on 50 coins never chosen, the rules earn half (breakouts) to a quarter (OWN16) of what they earn on our 25. Either our 25 were picked knowing which coins would still
matter in 2026 (then every figure on them to 2021 is too high, the bot's too), or the others are smaller coins where the rules work less (then ours are fine).
RULES, written before any result of this file (2026-12-24 Paris), days 2018-08-26 to 2021-12-31, Binance spot:
- Members: each day the 25 most traded over the 30 days before (value in dollars), among all pairs, ours included, dead ones included; without the 4 final coins (never read),
  dollars, currencies, gold, wrapped and leveraged tokens. Listed 90 days. This is what one could have picked at the time, and what choosing the most traded coins today is.
- Four rules unchanged: heavy_breakout, heavy_up_rising, flat_after_rise (4h), OWN16 (1h). t after 9.5 bps and funding, one bar late, per dollar traded.
- Inside the members, the gain per dollar traded of OUR coins and of the OTHERS, on the same days and of like size. The share of the members that are ours, by year.
- HINDSIGHT is said for a rule if the others earn less than half of ours inside the members; SIZE if they earn at least three quarters; between: not decided. The spread of the difference by
  drawing the 30-day blocks again (1,000 draws): if 0 is inside 5 to 95 of 100, it is said to be uncertain.
- A rule STANDS at the time if t is at least 2.0 and one bar late above 0. Counted as 4 variants (174).
- Expected: hindsight, in part; heavy_breakout stands, OWN16 does not.
Why this can't leak: members from the days before; closed bars; positions earn from the next bar."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import unseen_breakouts as B, unseen_coins as U, patterns as P
from patterns import candles, fast, hold
HERE = Path(__file__).resolve().parent; A = "2018-08-26"
def merged(bar):
    own = candles.panel(bar); own["value"] = own["close"] * own["volume"]
    oth = pd.read_pickle(B.F) if bar == "4h" else {f: pd.read_pickle(U.DIR / f"{f}.pkl").astype(float) for f in ("close", "value")}
    ix = own["close"].index.union(oth["close"].index); px = {k: pd.concat([own[k].reindex(ix), oth[k].reindex(ix)], axis=1) for k in oth}; px["ours"] = list(own["close"].columns); return px
def members(px, bar, n=25):
    C = px["close"]; day = int(24 / fast.H[bar]); v = px["value"].resample("D").sum(min_count=1).rolling(30, min_periods=20).mean().shift(1); old = C.notna().cumsum() > 90 * day; old[px["ours"]] = C[px["ours"]].notna()   # candles.panel already starts ours 90 days after their listing
    return v.reindex(C.index.normalize()).set_axis(C.index).where(old & C.notna()).rank(axis=1, ascending=False) <= n
def judge(p, C, M, bar, ours):
    n = M.sum(axis=1).replace(0, np.nan)
    def one(late=0, cost=fast.COST): h, r, g, c, f, t, m = fast.run(p, {"close": C, "bar": bar, "from": None}, late, cost); return (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[A:], g[A:], t[A:]
    d, g, t = one(); L = one(1)[0]; o = [c for c in C if c in ours]; x = [c for c in C if c not in ours]; S = pd.DataFrame({"go": g[o].sum(axis=1), "to": t[o].sum(axis=1), "gx": g[x].sum(axis=1), "tx": t[x].sum(axis=1)}).resample("30D").sum()
    e = lambda s: (1e4 * s.go / s.to, 1e4 * s.gx / s.tx); a, b = e(S.sum()); rng = np.random.default_rng(0); R = [np.subtract(*e(S.iloc[rng.integers(0, len(S), len(S))].sum())) for _ in range(1000)]; lo, hi = np.percentile(R, [5, 95])
    return {"t": U.tt(d), "sharpe": fast.sh(d), "late t": U.tt(L), "t at 15 bps": U.tt(one(0, 15e-4)[0]), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "per dollar traded, bps": round(1e4 * float(g.sum().sum() / t.sum().sum()), 1), "ours": round(a, 1), "the others": round(b, 1), "dollars traded on ours, of 100": round(100 * S.to.sum() / (S.to.sum() + S.tx.sum())), "ours minus others, 5 to 95 of 100": [round(lo, 1), round(hi, 1)],
            "reading": ("hindsight" if b < .5 * a else "size" if b >= .75 * a else "not decided") + (", uncertain" if lo < 0 < hi else ""), "STANDS": bool(U.tt(d) >= 2 and U.tt(L) > 0)}
if __name__ == "__main__":
    out = {}; px = merged("4h"); M = members(px, "4h"); C, ours = px["close"], set(px["ours"]); assert not U.FINAL & set(C) and C.columns.is_unique
    out["members that are ours, of 100"] = {int(y): round(100 * float(v.mean())) for y, v in (M[px["ours"]].sum(axis=1) / M.sum(axis=1))[A:].groupby(lambda i: i.year)}; out["members a day"] = {int(y): round(float(v.mean()), 1) for y, v in M.sum(axis=1)[A:].groupby(lambda i: i.year)}
    for n in B.NAMES: s, k, w = P.positions(px)[n]; out[n] = judge(hold(s & M, k, w), C, M, "4h", ours); print(n, out[n], flush=True)
    px = merged("1h"); M = members(px, "1h"); out["OWN16"] = judge(U.own16(px["close"], M), px["close"], M, "1h", ours); print("OWN16", out["OWN16"]); print(out["members that are ours, of 100"], out["members a day"])
    (HERE / "at_the_time.json").write_text(json.dumps(out, indent=1) + "\n")
