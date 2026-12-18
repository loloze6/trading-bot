# Topic 71: why the coin ranking was not used, and what to do with it

Status: parked (the operator, 2026-12-08), to reopen after the live start; the live start is not settled: `live_preparation/06_live.md` (2026-12-08) says no real order sent, `NEXT_STEPS.md` says first live order 2026-12-09  
Where: the coin ranking (topic 69; `live_preparation/coin_choice.md`, its helper `live_preparation/coin_choice/helper/ranking.py`); the live list (next steps F4)  
Opened: 2026-12-08, by the operator: "We have created a currency ranking. We don't use it because of profit while it
should have selected the ones with optimized cost, so that should have added better profit, no? ... Either the ranking
is wrongly designed, or by pure luck the profit is bad, or something else, but either we remove it, we enhance it, or
we use it."

## Question
**Why did the ranking's choice of coins earn less than the coins the strategies were tested on, and should the ranking
be removed, enhanced or used?**

## The words
| Word | Meaning |
|---|---|
| **The ranking** | topic 69's order of coins: each coin's expected Sharpe after its costs, then added one by one where it raises the portfolio's score most (cost against diversification, `../common/` words in topic 69) |
| **Tested coins** | the coins v8's strategies have a record on (its 25 research coins and the final test's 7), minus the operator's exclusions |
| **New coins** | coins no strategy had traded before the coin-choice replay (here ALICE, APT, QNT, BAT, CFX, ICP, ARB, AXS, PAXG) |

## Seen (2026-12-08; `../runs/COIN_CHOICE_REPLAY_RUN.md` and the designer's comparison on the same pipeline, 500 USD, measured costs, rounded)
| List | Sharpe, all years | Sharpe from 2022 | 2025 | 2026 |
|---|---|---|---|---|
| The ranking's top 25 (9 new coins) | 1.87 | 1.34 | −0.24 | −0.11 |
| The tested coins, 24 (the live choice) | 2.21 | 1.46 | 0.04 | 0.07 |

1. **The ranking did not pick the cheapest coins.** Several of its new coins cost more per trade than the tested ones
   (measured: ALICE 23 bps, BAT 20, AXS 19, CFX 18, against 5 to 10 for most tested coins). In Sharpe units the cost
   differences are small (net Sharpe 0.70 to 1.15 across its top 30), so diversification (a low correlation with the
   coins already taken) decided most of the order: PAXG (correlation 0.15 with the crypto market) came 3rd.
2. **Its first assumption failed on the new coins:** every coin was to earn the same Sharpe before costs. From 2022,
   per coin, before costs: new coins 0.47 on average (9), tested coins 1.07 (21 research) and 1.17 (7 final test). They
   earned alike in 2022–23 (1.32 against 1.23–1.27), less in 2024 (0.87 against 1.62–1.94) and in 2025–26 (−0.21
   against 0.34–0.39). With 9 coins the gap is about 2 standard errors: a sign, not a proof.
3. **The correlation with the market does not explain a coin's Sharpe** (37 coins: rank correlation 0.06).
4. The research coins (where the strategies were chosen) and the final test's coins (never used to choose) earn the
   same per coin and per period: the choice of strategies did not flatter the coins themselves, at this level.

## The three explanations to test (the operator's)
| Explanation | What would show it | Measured? |
|---|---|---|
| **The ranking is wrongly designed** | (a) the diversification term uses the coins' price correlations, while the portfolio adds the strategies' returns on each coin; (b) "every coin earns the same" is false for some kind of coin; (c) the cost term is too small to matter, so the ranking is a diversification ranking | (b) seen on 9 coins; (a), (c) not measured |
| **Luck** | the gap disappears on more coins or other years | not measured (9 coins, about 2 years of the weak period) |
| **Something else** | the new coins' history comes from other sources (Binance, Kraken spot) than the tested coins' (Kraken), or is shorter (fewer warm-up years, mostly the weak years); a kind of coin (young, without a standard category) the strategies suit less | not measured |

## Options (to decide when reopened)
| Option | Gain | Risk |
|---|---|---|
| Remove it: the live list is the tested coins | simple, one rule | the cost and the diversification are no longer measured when coins change |
| Enhance it: correlations of the strategies' returns instead of prices; a coin's expected Sharpe from its kind (tested or not, category, age) rather than one number for all | keeps one formula in Sharpe units | a new assumption to check |
| Use it inside the tested coins: rank only coins with a record | the cost and the diversification still order the list | fewer candidates |

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-08 | Parked; the live list is the tested coins (A, 24) at a 40 % accepted fall | the operator | the live start first; the ranking's fault to understand before removing, enhancing or using it | |

## Status and next
Parked until after the live start. When reopened: measure (a), (c) and "something else" first, then choose among the
three options.
