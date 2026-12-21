---
line: 7.g patterns
backtest: 134-02.b1_agitated-deep-fall-next-day-rise_1d
idea tested: 134-02.b1_agitated-deep-fall-next-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4258 USD
---
## Findings
- **F1:** The tested premium after falls is real in sign but small and noisy in the agitated market. Next-day excess returns are +25 bps (t 0.65, 406 cases) for a fall of 0.5 to 1 usual daily swings, +122 bps (t 1.65, 186 cases) for 1 to 1.5, +65 bps (t 0.70, 88 cases) for 1.5 to 2, +135 bps (t 1.20, 42 cases) for 2 to 3, and +702 bps (t 1.82, 14 cases) beyond 3. Not one band reaches t 2, which fits step 5's slope t of 1.15 and a size of 0.030 of a usual move against a cost equal to it.
- **F2:** The brief's two-sided premium does not appear: up days are followed by underperformance, not a rise. Across all bars the next-day excess return is -29 bps (t -1.57, 1627 cases) after a day of 0 to 0.5 swings up, -28 bps (t -1.32, 995 cases) after 0.5 to 1, and -20 bps (t -0.74, 506 cases) after 1 to 1.5. The slope of the next-day excess return on the day's move in swings is -24.6 bps per swing (t -2.00, 7195 cases, 1904 days).
- **F3:** The same one-day give-back on the day's move in swings shows on every coin. The slope is negative on all 8 coins: ZEC -47 bps (t -2.47), ATOM -77 (t -2.02), DOGE -86 (t -1.69), LTC -23 (t -1.43), TRX -50 (t -1.32), ADA -28 (t -1.05), BTC -5.6 (t -0.53) and XRP -0.3 (t -0.01). By era it is +8 bps (t 0.41) in w1-6, -29 (t -1.72) in w7-12 and -38 (t -1.88) in w13-18.
- **F4:** Where the day closes inside its own range grades the next day, in both directions, across all bars. The next-day excess return falls step by step from +33 bps (t 1.26, 1045 cases) for a close in the lowest fifth of the range, to +15 (t 0.72) in the second fifth, -3 (t -0.15) in the middle fifth, -16 (t -0.85) in the fourth fifth and -26 bps (t -1.35, 1540 cases) in the highest fifth. The slope is -84 bps from low close to high close (t -2.39, 8212 cases, 2173 days).
- **F5:** The close-in-range give-back is negative in 8 of 9 regime cells and strongest in choppy markets. In choppy agitated the slope is -217 bps (t -2.18, 654 cases), in choppy unknown -229 (t -1.89) and in falling unknown -181 (t -2.03); the one exception is rising calm at +40 (t 0.57). By era it is +3 (t 0.07) in w1-6, -104 (t -1.90) in w7-12 and -115 (t -2.04) in w13-18.
- **F6:** The rebound after a sharp fall comes mostly from falls that close near the day's low. After a fall of more than 1.5 swings, a close in the lowest fifth of the range is followed by +139 bps (t 2.32, 199 cases), the second fifth by +94 bps (t 0.99, 137 cases), and a close above the middle by -200 bps (t -1.02, 13 cases). This low-close rebound is already held in choppy markets (076-02.b1, 077-01, 077-03.d1, 103-02.g1.d1.b1.g2).
- **F7:** The other angles show nothing that stands out:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `134-02.b1.g1_close-in-range-next-day-reversal` (from F4, F5, F2, F3): The nearer a day's close sits to its high within that day's range, the lower the coin's return over the next day. The nearer it sits to its low, the higher that return.
- `134-02.b1.g2_choppy-agitated-high-close-fade` (from F5, F4, F2): In a choppy, agitated market, the nearer a day's close sits to its high within that day's range, the lower the coin's return over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
