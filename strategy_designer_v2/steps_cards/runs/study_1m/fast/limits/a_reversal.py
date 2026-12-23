"""Strategy A: the last hour's partial reversal (finding 27), entered by an order that waits for the price.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/a_reversal.py
RULES, written before any result (2026-12-24):
- At each hour's close, x = the hour's move / the coin's usual hourly move (30 days), cut at 2. Against it: buy after a fall, sell after a rise. Size |x|/2 x a quarter of the coin's money (4 decisions held together, as finding 27).
- Entry: a limit at distance d from the close, away from us, for 60 minutes: d = 0 (the best price on our side), 0.5, 1 usual hourly moves. Not filled: dropped.
- Out 4 hours after the decision: `market`, or `limit`: at the best price on our side for 60 minutes, then at market.
- 6 VARIANTS: 3 distances x 2 exits. Bar (BRIEFS rule 4): t >= 2.5 after costs, still earning one hour late, Sharpe above 0 in at least 3 of 2018, 2019, 2020, 2021.
- Expected: the orders filled are those where the price went on falling, so much of the 8.5 bps a dollar traded goes; at d = 0 with both ends at a limit a little may be left.
- WRONG (the ceiling of 2.9 is not reachable) if no variant has t >= 2.5.
Why this can't leak: x, the usual move and the limit use closed hours; the order is live from the next minute (sim.py)."""
import numpy as np, sim, book
def rule(a, d, ex, hold=4):
    B = sim.bars(a); c = B["c"]; s = book.swing(c); x = np.clip(np.concatenate([[np.nan], c[1:] / c[:-1] - 1]) / s, -2, 2) / 2; w = -np.sign(np.nan_to_num(x)); lim = sim.near(a, B["i"], w) if d == 0 else c * (1 - w * d * s)
    return sim.orders(B["i"], w, np.nan_to_num(np.abs(x)) / hold, lim, 60, B["i"] + 60 * hold, rest=60 if ex == "limit" else 0)
if __name__ == "__main__":
    R = [book.result(rule, f"A d{d} {ex}", (d, ex), verbose=False)[0] for ex in ("market", "limit") for d in (0, .5, 1)]
    book.table(R, ["sharpe", "t", "sharpe before costs", "late", "2 bps beyond", "5 bps + spread", "orders filled %", "gain a filled trade, bps", "its error", "costs", "after costs", "the filled, from the decision's price", "missed, would have made", "all, if every order were filled there", "right, of 100", "filled, trades a day"])
    for o in R: print(o["name"], o["sharpe by year"], o["purchases, sales: after costs"], o["beside the bot"])
