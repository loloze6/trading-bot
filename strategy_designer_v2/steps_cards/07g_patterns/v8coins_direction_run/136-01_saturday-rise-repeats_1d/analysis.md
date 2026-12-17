---
line: 7.g patterns
backtest: 136-01_saturday-rise-repeats_1d
idea tested: 136-01_saturday-rise-repeats
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4278 USD
---
## Findings
- **F1:** The tested forecast has no gradient on its own Saturdays. Ranked into fifths by the Friday forecast, the next Saturday's excess return scaled by usual move is +0.130, +0.107, +0.077, +0.136 and +0.039 from the lowest fifth to the highest. Every t is under 1.5, with 94 to 116 Fridays per fifth. So a coin's own recent Saturdays say nothing about its next one, and whatever Saturday gain exists is not carried by the forecast.
- **F2:** Saturday is the best weekday but cannot be told from chance. The next-day excess return into Saturday is +48 bps (t 1.89, 310 days, 1165 cases) and into Friday +38 bps (t 1.26). Into Sunday it is -24 bps (t -1.03). Across years the Saturday excess swings between -21 and +156 bps, and no year has |t| above 1.5.
- **F3:** The Saturday excess looks larger in agitated markets: +98 bps (t 1.96, 145 days) against +7 bps in calm ones (t 0.26, 177 days). The only cell past 2 is falling agitated, at +86 bps (t 2.49), and it rests on just 30 days and 68 cases.
- **F4:** The day after a coin's lowest fifth of scaled daily returns, its next-day excess is +0.103 usual moves (t 1.85, 574 days). In agitated markets this rises to +0.207 (t 2.57, 205 days, 352 cases), while the other four fifths sit near 0 (|t| ≤ 1.2). This is a one-day rebound after a sharp fall in an agitated market.
- **F5:** The regime splits of the next-day excess show no consistent pattern. By trend the t values are between -0.56 and +1.04 (rising +19 bps, falling -8, choppy -5). By trend and agitation the largest is choppy agitated at +60 bps (t 1.51). Splitting by each coin's own volatility quartile gives |t| ≤ 0.68. Calm Thursdays, at -83 bps (t -2.54), are a single cell among about 150 examined.

## Ideas
- No ideas: I examined about 150 cells, covering weekday, regime, the size of the day's and the 5-day move, volatility, the forecast's fifths and the years. Only isolated cells reach |t| of about 2.5, which is within what chance gives over that many looks. The single coherent one, the agitated rebound after a sharp fall (F4), repeats rebound ideas the map already holds: falling agitated (047-01.b1, 041-03, 036-01.g1.b1) and choppy agitated (077-01, 076-02.b1). The tested own-Saturday effect shows no gradient at all (F1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
