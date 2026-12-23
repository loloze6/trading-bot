"""Strategy C: only the falls. A purchase waits far under the price every hour; nothing is sold short.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/c_falls.py
Known before: b_levels.py and b_check.py, on the same days: purchases gain, sales lose. So "purchases only" is chosen after a result: it is counted, and the bar is higher.
RULES, written before any result of this file (2026-12-24):
- As strategy B: every hour, 60 minutes, k usual hourly moves (30 days) under the close, size 1/H of the coin's money, out at market H hours after the decision.
- 8 VARIANTS: k = 3, 4, 5 with H = 4 | k = 4 with H = 1 and 8 | the ladder: a quarter of the size at each of 3, 4, 5, 6, H = 4 | `half`: k = 3 and 4, H = 4, but out at a limit as soon as half the distance to the
  hour's close is won back (at market after 4 hours if not).
- 24 + 8 = 32 tried. BAR: t >= 3.3 after costs on BOTH fills (a tick; 20 bps beyond), still earning one hour late on both, 3 of the 4 years 2018 to 2021 above 0 on both.
- Read too, no bar: t without the market's own move (a purchase also earns from a rising market), t without the 10 best days.
- Expected: k 3 and 4 around t 4 and 3.5 (seen by side in b_check.py); the ladder the steadiest; `half` right more often, earning less a trade.
Why this can't leak: closed hours only; orders live from the next minute."""
import numpy as np, pandas as pd, sim, book
def rule(a, ks, H, half):
    B = sim.bars(a); c = B["c"]; s = book.swing(c); P = [sim.orders(B["i"], 1., np.isfinite(s) / H / len(ks), c * (1 - k * s), 60, B["i"] + 60 * H, tgt=c * (1 - k * s / 2) if half else None) for k in ks]; return pd.concat(P, ignore_index=True)
V = {"k3 H4": ((3,), 4, 0), "k4 H4": ((4,), 4, 0), "k5 H4": ((5,), 4, 0), "k4 H1": ((4,), 1, 0), "k4 H8": ((4,), 8, 0), "ladder H4": ((3, 4, 5, 6), 4, 0), "k3 half": ((3,), 4, 1), "k4 half": ((4,), 4, 1)}
if __name__ == "__main__":
    R = [book.result(rule, f"C {n}", v, verbose=False)[0] for n, v in V.items()]; book.table(R)
    for o in R: print(o["name"], "| a year %", round(365 * o["a day, % of the account"], 1), "| 20 bps", round(365 * o["20 bps beyond"]["a day, %"], 1), "| worst fall", o["worst fall %"], "| money at work %", o["money at work %"], "| exits %", o["exits %: target, protection, due limit, due market"])
