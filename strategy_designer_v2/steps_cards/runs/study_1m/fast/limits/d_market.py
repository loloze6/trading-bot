"""Strategy D: the same falls, bought AT MARKET once the price has crossed the level. No order waits, so no doubt about its fill.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/d_market.py
RULES, written before any result (2026-12-24):
- The level of strategy C (k usual hourly moves under the hour's close, 60 minutes). When a minute trades beyond it by a tick, a market purchase is sent at that minute's end and paid at the NEXT minute's open, 9.5 bps. Exits as strategy C.
- 4 VARIANTS: k = 3, 4 with H = 4 (all at market); k = 3, 4 `half` (out at a limit at half the way back from the level, else at market after 4 hours; if the price is already past it, out at the next open, at market cost).
- 32 + 4 = 36 tried. BAR: t >= 3.3 after costs; for `half` on both fills of its exit; 3 of the 4 years above 0. "Late" here = the purchase an hour after the crossing: shown and, by the rule (b) of the bar, asked above 0.
- Shown too: the purchase 2 and 5 minutes after the crossing.
- Expected: less than strategy C by the 7.5 bps of cost and by the first minutes' return. If it passes, the bot can do it with the orders it already sends, if it looks at the price every minute.
Why this can't leak: the crossing is seen in a closed minute; the purchase is paid at a later minute's open."""
import numpy as np, sim, book, c_falls
def rule(a, ks, H, half, wait=0):
    O = sim.walk(a, c_falls.rule(a, ks, H, half)); O = O[(O.em >= 0)]; return sim.orders(O.em.to_numpy() + wait, 1., O["size"], 1e12, 60, O.x, tgt=O.tgt)
V = {k: c_falls.V[k] for k in ("k3 H4", "k4 H4", "k3 half", "k4 half")}
if __name__ == "__main__":
    R = [book.result(rule, f"D market {n}", v, verbose=False)[0] for n, v in V.items()]; book.table(R)
    book.table([book.result(rule, f"D market {n}, {w} min after", (*V[n], w - 1), save=False, verbose=False)[0] for n in ("k3 H4", "k4 H4") for w in (2, 5)])
