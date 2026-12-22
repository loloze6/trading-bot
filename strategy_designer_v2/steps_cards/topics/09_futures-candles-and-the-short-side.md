# Topic 09: Futures candles for a pre-live check, and the short side

Status: open  
Where: research and live  
Opened: 2026-11-18 (the live session's comparison)

## Question
How far do backtests on spot candles differ from what the bot does live on futures, and does it matter?

## Seen
- Live trades Kraken futures; the research backtests spot. Prices differ by 0.002 % to 0.05 %: 5 decisions in 321
  days differ (the 0.2 rule on a knife edge), at most 8.67 per 1,000.
- Futures candles start 2022-03-23 (ZEC 2022-08-24): they cannot replace spot for the folds (B and C are 2018 to 2021).
- Funding is the larger difference, and it is not modelled. In rising markets longs usually pay shorts, so the backtest
  understates what a short earns live (2026-11-19).

## Why it matters
An idea going live should be checked on the prices and costs it will trade at.

## Options
| Option | Gain | Risk |
|---|---|---|
| The data source as a backtest setting (spot by default) and a pre-live check on futures candles from 2022-03, funding modelled | the live conditions tested | shared code; funding data to gather |
| A brief testing the short side on purpose (side "short" or "long and short"), once funding is modelled | the short side judged with its real income | waits for funding |

Recommended: both, when a topic opens.

## The design of the one price series (2026-12-22; agreed in principle by the operator: "agree on spot / perp point ... reuse it to warm a live bot as well. We need to be consistent")
**Measured** (30 coins, Kraken's daily candles of both markets, from each coin's first Futures day to 2026-12-20; medians over the coins):
| | Spot against Futures |
|---|---|
| Daily returns | correlation 0.996; the closes differ by 0.09 % (1.2 % on the worst day in 100) |
| A day's range (high to low) | correlation 0.97 |
| **Traded volume** | **another thing:** Futures trade 0.16 of spot's in 2022-23 and as much as spot in 2026; a day's volume against its own 60-day average: correlation 0.59 |
So a strategy reading prices decides the same on both; one reading volume does not. v8 holds 2 (15 % of its weight), v27 held 6 (23 %): the bot already reads Futures' volume, the research spot's.

**The series, one rule for every coin and bar size:** spot until the day before the coin's first full Futures day, Futures from it, price and volume together. The spot volume before the join is multiplied
by one number (Futures ÷ spot, median of the first 60 common days), so that a volume compared with its own past does not jump at the join.
| Piece | What changes |
|---|---|
| Files | `trading-bot/local_data/`: one more file per coin and bar size (hourly, 4-hour, daily), written by a new tool from Kraken Futures' public candles (free, no key) and today's spot files; today's files stay |
| Backtest | the price source as a run's setting; spot stays the default, so every record of today is unchanged |
| Bot | the warm-up reads the joined file up to the fetch, then Futures as today: a coin's history becomes 1,650 days for the youngest (NEAR), against 1,301 (SHIB) |
| The records | from 2022 on only (before, the series is today's): v28's strategies and v8's on the live coins, for tests 3 to 5; the other candidates when they are next read |

**It also fills the missing hourly prices** of XLM, SOL, UNI, LINK and SHIB after 2025-12-31.
**Why it cannot leak:** each bar is the market's own at that time; the one number is a constant that no comparison of a volume with its own past sees.
**Proof before any merge:** spot chosen, every file of a fixed run is byte-identical; joined, the bars before the join equal spot's and after it Futures'; the bot's rehearsal and the engine decide the same on the joined series.

## Decisions
| Date | Decision | By |
|---|---|---|
| 2026-12-22 | One series for the backtest and the live bot, spot then Futures, its warm-up included; first for tests 3 to 5 | the operator (the principle); the build of the shared code: waits for the go |

## Status and next
Opens with the pre-live work.

## Links
Topic 19 (the 0.2 rule), topic 26.
