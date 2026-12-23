"""The rule that passed (b_levels.py `k 4 H4`), unchanged, on every OTHER coin Binance spot listed against USDT to 2021, dead ones included (fetch_others.py).
  STUDY_CACHE=DIR MINUTES=others VENV_PYTHON runs/study_1m/fast/limits/others.py
RULES, written before any result (2026-12-24):
- Same orders, same fills, same costs. Two readings: purchases and sales (the rule as it passed); purchases only (thought of after seeing that sales lose on the research coins: this is its clean test).
- An order is sent only on a coin whose traded value over the last 30 days is at least 1 million USD a day (known at the time): nobody could trade the others. Equal money over all the coins listed since 90 days.
- It is real if, on the 20 bps fill, t is at least 2.0 for purchases only AND purchases and sales together stay above 0; and purchases still earn without their 10 best days. It is the survivors' luck if purchases have t under 1 there.
- Not a new variant for the rule as it passed (nothing is chosen here); purchases only: 1 variant (25 tried).
Same years as the choice, so the same market falls: this tests the coins, not the years.
ADDED before this file ever ran (2026-12-24), after c_falls.py: its best variant on both fills, `k4 half` (purchases 4 usual moves under, out at a limit at half the way back, else at market after 4 hours), unchanged, same test:
t at least 2.0 on the 20 bps fill, and above 0 without its 10 best days. Nothing is chosen here: no new variant.
ADDED before this file ever ran, after d_market.py: `market k4 H4`, the same falls bought at market in the minute after the crossing (no fill in doubt), same test: t at least 2.0, above 0 without its 10 best days.
Why this can't leak: the list holds every pair that had a file, whatever became of it; the value filter uses closed hours only."""
import json
import numpy as np, pandas as pd, sim, book, b_levels, c_falls, d_market
def liquid(a, B, usd=1e6): return pd.Series(B["v"] * B["c"]).rolling(720, min_periods=600).sum().to_numpy() / 30 >= usd
def rule(a, buys):
    O = d_market.rule(a, *d_market.V["k4 H4"]) if buys == 3 else c_falls.rule(a, *c_falls.V["k4 half"]) if buys == 2 else b_levels.rule(a, "k", 4, 4); B = sim.bars(a); ok = pd.Series(liquid(a, B), index=B["i"]); O = O[ok.reindex(O.i // 60 * 60 + 59 if buys != 3 else O.i // 60 * 60 - 1).to_numpy()]; return (O[O.side > 0] if buys else O).reset_index(drop=True)
if __name__ == "__main__":
    print(len(book.COINS), "coins"); R = []
    for n, b in (("both", 0), ("purchases", 1), ("purchases, half", 2), ("market", 3)):
        o, T, d = book.result(rule, f"others k4 H4 {n}", (b,), verbose=False); R.append(o); k = T[T.em >= 0]; print(n, "| without the 10 best days:", book.st(d.drop(d.nlargest(10).index)), "| coins with a fill", k.coin.nunique(), "| fills", len(k), "| coins that earn", int(((k.g - k.fee) * k["size"]).groupby(k.coin).sum().gt(0).sum()))
    book.table(R)
