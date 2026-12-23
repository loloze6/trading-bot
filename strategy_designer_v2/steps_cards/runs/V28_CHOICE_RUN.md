# Test 3 of v28 against v8 (2026-12-23)

**Final answer: BETTER** (`orchestration/combine/portfolios/v28/path_to_live.json`, 24 live coins, joined prices, 2016-01-02 to 2026-08-31, 0 backtests missing, both versions at a 20 % worst fall as traded):
| | v28 | v8 |
|---|---|---|
| A year, all years | +63.6 % | +48.7 % |
| Sharpe | 2.62 | 2.14 |
| 2022 / 2023 / 2024 | +32.9 / +49.2 / +99.6 % | +3.1 / +69.7 / +81.0 % |
| 2025 / 2026 to August | +17.3 / -7.9 % | -1.8 / -1.1 % |

Lead 9.5 % a year, luck 3.2 %; lead from 2022 7.1 %.

**The costs, named by the live bot's trades** (`v28_choice/live_fills.csv`, 336 fills, 1,120 USD, 44 hours, 2026-12-09 to 23; `v28_choice/fills_cost.json`): paid 9.5 bps a trade, error 0.4; measured on the book 10.0; the engine 16.3, 16 errors away. The same set without each of the 3 largest hours.
Read on orders of about 3 USD on average: a larger account pays more on the thin coins, not measured.
**Before test 5:** the bot's file must carry the size of this test (max drawdown factor 0.99 on the live coins, measured costs); the bot's tool still measures it on the research coins (1.02, a 24 % worst fall on the live coins).

## The first answer and why it was not final
**First answer: KEEP LIVE** (git, `5a64a3af440`): lead -0.7 % a year, luck 2.7 %, lead from 2022 +0.7 %. 24 live coins, joined prices, 2016-01-02 to 2026-08-31, 1,008 backtests, 0 missing.

**Corrected before any answer was read** (`c2b9964c9c8`): each version's size is measured on the 24 live coins' own backtests, as the rule says; the code read the file's factors (19 research coins, spot prices, a median for the 5 others).
With the uncorrected size the answer would have been BETTER (lead +17.4 %), at unequal risk (worst falls as traded 24.2 % against 18.9 %).

**What the answer depends on.** The return is computed at the costs measured on Kraken's order book (9.4 bps a trade on average over the 24 coins), the worst fall that sets the size at the engine's (16.0 bps). v28 trades more, so the engine's costs deepen its fall more.
Read after the answer, so it decides nothing; both versions at a 20 % worst fall:
| Costs, for the return and the fall | Lead, a year | Luck | Lead from 2022 | v28 / v8, a year from 2022 | 2025 to Aug 2026 |
|---|---|---|---|---|---|
| the engine's | -3.4 % | 2.7 % | -3.2 % | 15.6 / 19.3 % | -3.7 / -5.1 % |
| measured on Kraken | +10.1 % | 3.2 % | +7.7 % | 37.9 / 27.7 % | +5.1 / -2.2 % |

**v28's worst fall at the factors** goes from 19.6 % (spot, 19 coins) to 29.5 % (joined, the same 19) and 29.3 % (24 coins); v8's from 21.7 to 22.9 and 22.8 %. The price series does it, not the coins. Its 8 hourly strategies earn half as much from 2022 on the joined prices (0.53 against 1.03 % a year of the coins' money, before the size); the 25 daily ones 2.53 against 2.68.
Not the cause: a bounce of spot's hourly prices (an hour's return against the one before: -0.012 on spot, -0.015 joined).

**Which costs are true: settled by the live bot's own trades** (the operator, 2026-12-23: "Go, check the real fees then rerun test 3"). The rule, written before any trade was read, is in `orchestration/path_to_live/helper/fills_cost.py`:
each trade's price against Kraken's mark price one second before it, plus the fee, averaged by money; the closer cost set is used for the return and the fall, if it is at least 2 standard errors from the other and still named without each of the 3 largest hours. Else the trades cannot tell and KEEP LIVE stands.
Test 3 is then run once more; that answer is final.
