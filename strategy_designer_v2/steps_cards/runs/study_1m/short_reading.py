"""How often a true Sharpe passes the reading of 2025-01 to 2026-08 (607 days): Sharpe >= 1.0, and still above 0
without its 20 best days. Daily gains drawn at random (fat tails, 4 degrees of freedom). No market data is read."""
import numpy as np
R = np.random.default_rng(1); D, N = 607, 20000
for true in (0, .5, 1, 1.5, 2, 3):
    x = R.standard_t(4, (N, D)) / 2 ** .5 + true / 365 ** .5
    s = x.mean(1) / x.std(1) * 365 ** .5
    rest = np.sort(x, 1)[:, :-20].sum(1)
    print(f"true Sharpe {true}: >=1.0 {np.mean(s >= 1):.0%}; and without its 20 best days {np.mean((s >= 1) & (rest > 0)):.0%}")
