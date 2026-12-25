# The learning model's one bet, paid where it costs least
2026-12-24, 23:05 Paris. One variant, frozen; definitions, mark and expected outcomes committed before (`cheapest.py`). From 2022 on NOT blind.

**No.** On Kraken's mark price, 2022-03 to 2026-08, own costs, 5 minutes late: Sharpe 0.18 (0.4 errors); beside the bot 1.74 -> 1.50 where +0.20 was asked; 2025-26 at -0.12. Both conditions fail.
**Why (measured):** the coins cheapest for their moves cost a quarter less a dollar (8.9 bps against 11.8), and the gain a dollar falls by as much (10.0 against 13.3): what the coins add of their own is lost. The bet moved to cheap coins is better than the same bet on all coins alike (0.18 against -0.04), not than the model.

| Own costs, 5 minutes late | Sharpe (t) | net bps a dollar x dollars a day | before costs; cost | by year | one hour late | 2025-26 | beside the bot |
|---|---|---|---|---|---|---|---|
| **To 2021: the average, 5 coins** | 1.53 (3.0) | 6.1 x 4.22 | 17.3; 11.0 | 0.73 2.64 0.53 2.21 | 1.27 | | |
| the model, all coins | 1.89 (3.7) | 7.3 x 4.33 | 21.3; 13.7 | 1.85 3.38 1.37 1.52 | 1.27 | | |
| the average, all coins alike | 0.89 (1.7) | 3.4 x 4.18 | 16.8; 13.1 | 1.06 2.10 0.38 0.52 | 0.51 | | |
| **From 2022, Kraken's mark: the average, 5 coins** | 0.18 (0.4) | 1.0 x 1.97 | 10.0; 8.9 | -1.60 0.43 2.32 0.10 -0.84 | -0.28 | -0.12 | 1.74 -> 1.50 |
| the model, all coins | 0.25 (0.5) | 1.4 x 1.89 | 13.3; 11.8 | -1.92 0.23 3.00 -0.04 -0.70 | -0.18 | -0.21 | 1.74 -> 1.54 |
| the average, all coins alike | -0.04 (-0.1) | -0.2 x 1.93 | 11.0; 11.1 | -2.61 0.00 2.82 -0.19 -0.90 | -0.45 | -0.35 | 1.74 -> 1.44 |
| **From 2022, Binance: the average, 5 coins** | 0.08 (0.2) | 0.4 x 2.09 | 9.7; 9.2 | -1.53 0.41 2.27 0.19 -0.89 | -0.42 | -0.06 | 1.77 -> 1.49 |

Link of its days with the bot's: 0.33 (the model on all coins 0.32).

**Read before in another form:** `rise/trade.md`, "model | 5 coins", said the same: under 0 every year but 2024.

| Expected | Happened |
|---|---|
| The study session: cost down by a third or more, the gain too, +0.0 beside the bot | cost down by a quarter, the gain by a quarter; -0.24 beside the bot |
| Mine: cost down by 40, gain by 15 to 25 of 100; to 2021 1.5 to 2; from 2022 0.3 to 0.6; beside the bot -0.1 to 0 | 25 and 25; 1.53; 0.18; -0.24: right to 2021, too kind after |

**Limits.** To 2021 the costs are those of 2022, and choose the coins too (known later only); in 2018 only two coins had 120 days before, each held half. One seed. Not rebuilt by a checker.

| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| L5 | Moving the learning model's market bet to the 5 coins cheapest for their moves does not make it pay | own cost, 5 minutes late: Sharpe 0.18 (0.4) from 2022, 1.53 (3.0) to 2021; beside the bot -0.24 | 2018-04 to 2026-08; from 2022 not blind | measured: a quarter less cost, a quarter less gain a dollar | 2024 alone above 0.5 from 2022 | closes the question: the bet is too small for any of our coins' costs | `learning/cheapest/` |
