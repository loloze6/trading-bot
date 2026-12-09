---
line: 7.c no effect
backtest: 114-05.c1_calm-jumpy-rise-gives-back_1d
idea tested: 114-05.c1_calm-jumpy-rise-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4810 USD
---
## Findings
- **F1:** The tested idea is not there at 14 days in calm. My recomputed slope of the 14-day excess return on the share of the 28-day rise carried by its 3 largest up days is -0.095 (t -0.48, 103 rising calm cases), in line with the verdict's t -0.508 on 429 cases. The terciles fall in order (smooth -1.4 %, mid -4.1 %, jumpy -6.0 %) but none has a t beyond -1.35.
- **F2:** In an agitated market the market does the opposite of the idea: the more the 28-day rise came from its 3 largest up days, the more the coin kept rising. The slope of the excess return on the up-share was positive in all 6 readings (2 grid offsets × 3 horizons): 14 days +0.23 (t 1.22, 99 cases) and +0.36 (t 2.37, 103); 21 days +0.39 (t 1.11) and +0.51 (t 1.53); 28 days +0.58 (t 1.69, 47) and +0.35 (t 1.13).
- **F3:** Agitated rises continued on average whatever their shape. The mean excess return after a 28-day rise in an agitated market was +4.1 % over 7 days (t 2.34, 222 cases), +6.9 % over 14 days (t 1.71, 99) and +18.7 % over 28 days (t 2.50, 47). After a rise in a calm market it was -0.5 %, -3.9 % (t -1.05) and -3.8 %.
- **F4:** In calm, the idea's direction shows only at a 28-day horizon. The slope was -0.59 (t -2.27, 52 cases) at grid offset 0 and -0.26 (t -1.37, 52) at offset 7. The terciles were not in order (smooth +6.6 %, mid -12.2 %, jumpy -5.8 %), so this reading is weak.
- **F5:** The calm give-back after rises sits in the altcoins. Mean 14-day excess was -6.2 % for LTC (19 cases), -7.2 % for XRP (18) and -5.0 % for XMR (17), against -0.1 % for BTC (27). The BTC slope on the up-share is +0.04 (t 0.21).
- **F6:** Smoothness itself carries no continuation. The slope of signed 14-day continuation on the 28-day efficiency ratio is t 1.38 in calm (198 cases) and t 1.20 over all regimes (444). Plain 28-day momentum in calm has a t of -0.36. The falling side flips with the grid offset: calm 14-day down-share slope t +0.45 at offset 0 and t -4.11 at offset 7.

## Ideas
- `114-05.c1.c1_agitated-jumpy-rise-continues` (from F2, F3): In an agitated market, the more of a coin's 28-day gain came from its few largest up days, the more the coin rises over the next 14 days.
- `114-05.c1.c2_calm-jumpy-rise-28-day-giveback` (from F4, F1, F5): In a calm market, the more of a coin's 28-day gain came from its few largest up days, the rest of the period adding little or giving back, the more of that gain it gives back, over the next 28 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
