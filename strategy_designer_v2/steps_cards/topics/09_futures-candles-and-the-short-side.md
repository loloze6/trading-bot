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

**Which volume says more? (the operator, 2026-12-22; 30 coins, 41,755 coin-days, 2022-04 to 2026-08; each volume against its own last 20 days; Binance's spot volume as the wide market)**
| | Kraken spot | Kraken Futures | Binance spot |
|---|---|---|---|
| Moves with Binance's (correlation) | **0.78** | 0.62 | - |
| Goes with the size of the day's move | 0.39 | 0.33 | **0.44** |
| Says the size of the next day's move, the three together (t) | 1.7 | 2.1 | **7.0** |
| Says its direction (t, 1 to 5 days) | 1.4 to 1.9 | -1.1 to 1.2 | 0.0 to 0.8 |
A volume tells how much the price may move, not where. Kraken's two volumes are two small windows on the market; spot's is the clearer one, and the one the research used on ten years.

**The series, one rule for every coin and bar size (corrected 2026-12-22 by this measure):** the **price** is spot's until the day before the coin's first full Futures day, Futures' from it; the **volume is
Kraken spot's throughout**, in the backtest and in the bot. No join in the volume, so no number to rescale it. The bot reads each hour's spot volume from Kraken's public spot candles (free, no key).

| Piece | What changes |
|---|---|
| Files | `trading-bot/local_data/`: one more file per coin and bar size (hourly, 4-hour, daily), written by a new tool from Kraken Futures' public candles (free, no key) and today's spot files; today's files stay |
| Backtest | the price source as a run's setting; spot stays the default, so every record of today is unchanged |
| Bot | the volume from Kraken's spot candles in place of Futures'; the warm-up reads the joined file up to the fetch, then the exchange: a coin's history becomes 1,650 days for the youngest (NEAR), against 1,301 (SHIB) |
| The records | from 2022 on only (before, the series is today's): v28's strategies and v8's on the live coins, for tests 3 to 5; the other candidates when they are next read |

**As built (2026-12-22, the backtest part).** Where the data is and how it is made: `trading-bot/local_data/README.md`, 3.2b.
| Point | Built |
|---|---|
| The join | the first full day of the coin's **unbroken** history on Futures, the path to live's own count (FET has a hole of 116 days: its join is after it) |
| An hour nobody traded on spot | a bar with the Futures price and a volume of 0 |
| The end of a file | the first of the two markets' files to end: never a price without its volume |
| The setting | `PRICE_SERIES=joined` in front of a command; spot when absent. The run's record says "joined prices" on its data line; the live-coin records on the joined prices are kept apart (`live_preparation/coin_choice/records/joined/`), and tests 3 to 5 then read those only |
| Found on the way | 19 of the 66 daily files write a day with its midnight: matched as text, their volume was read as 0 after the join. Caught by the check below, fixed, tested |

**Its proofs (2026-12-22)**
| Question | Measured |
|---|---|
| Does anything change for a run on spot? | No: 6 strategies x 2 coins x 3 windows on the old code and the new, **300 files, 0 differ** (left out: a run's name, its time, the code's commit) |
| Does each bar hold what it should? | Yes: every bar of the files against both markets' files, by a second calculation: spot's rows before the join, Futures' prices and spot's volume from it, no spot bar lost |
| Does the workflow read it? | Yes: one strategy through the workflow's own runner on each series, its closes equal to that series' file on 100 % of the hours |
| Do the bot and the backtest decide the same on it? | Yes: v28's 36 strategies on 3 coins, September to December 2025: **108 of 108 records identical**, positions within half an order step, PASS |

**It also fills the missing hourly prices** of XLM, SOL, UNI, LINK and SHIB after 2025-12-31.
**Why it cannot leak:** each bar is the market's own at that time.
**Proof before any merge:** spot chosen, every file of a fixed run is byte-identical; joined, the bars before the join equal spot's and after it Futures'; the bot's rehearsal and the engine decide the same on the joined series.

## Decisions
| Date | Decision | By |
|---|---|---|
| 2026-12-22 | One series for the backtest and the live bot, spot then Futures, its warm-up included; first for tests 3 to 5 | the operator (the principle); the build of the shared code: waits for the go |

## Status and next
The operator's go of 2026-12-22 covers the backtest part (built, above). **Next, for the operator's go: the bot's part** (spot's volume read live, the warm-up on the joined file). **Parked idea:** Binance's volume as an information of its own (the widest market); the bot has no live source for it today (Binance's API refuses our machines; its public
archive comes a day late).

## Links
Topic 19 (the 0.2 rule), topic 26.
