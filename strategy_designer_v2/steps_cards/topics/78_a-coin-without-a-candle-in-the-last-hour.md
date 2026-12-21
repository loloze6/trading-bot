# Topic 78: a coin without a candle in the last hour of a period

Status: open (parked by the operator, 2026-12-20: "to note and park")  
Where: the backtest's hour-by-hour replay (`live_preparation/02_backtest_mode.md`, Test 2) and, to check, live's daily close  
Opened: 2026-12-19, by the designer, from session B's live steps of the night of 2026-12-18 (Test 2: 191 of 204
records identical, the 13 others all on ZEC) and the operator's question "so a bug identified on ZEC ? Why only this coin ?"

## Question
**When a thinly traded coin has no candle in the last hour of a day, does the bot close that day at the same time in
every mode?**

## Seen
- Session B, night of 2026-12-18 (`runs/NIGHT_20261218_MARKET_RAW_RUN.md`, stage 7): on the period 2025-01 to 2025-04
  (w28), every daily and 4-hour strategy on ZEC has one more last bar in the hour-by-hour replay than in the engine
  (121 against 120). Plain v8 on the code before the night does the same (168 of 180, the same 12 ZEC records): older
  than the market layer.
- The designer, 2026-12-19, the price files of the 13 coins of that run (`trading-bot/local_data/kraken_<COIN>USD_1h.csv`),
  2025-01-01 to 2025-04-30:

| | ZEC | each of the 12 other coins |
|---|---|---|
| hourly candles | 2,862 of 2,880 (18 missing) | 2,877 of 2,880 (the same 3 missing for all, 2025-01-25 15:00-17:00) |
| the period's last hour, 2025-04-30 23:00 | **missing** | present |

- Reading (not proven): the replay builds each day from the hourly candles; without the 23:00 candle it closes ZEC's
  last day only at the next candle (2025-05-01 00:00), so it counts one more day. The engine reads the daily file,
  which has the day.

## Why it matters
Live, a day whose last hour has no candle may be closed later than the clock's midnight, so the daily decision of a
thinly traded coin may differ from the backtest's on those days.

## Options
| Option | Gain | Risk |
|---|---|---|
| prove the reading: rerun one ZEC record of w28 with the 23:00 hour present, and ask the live session how live closes a day | the cause known | none; about an hour |
| close a day on the clock in every mode (a day ends at 00:00 whether a candle came or not) | one rule in every mode | a change to shared code; its proof by rerun |

Recommended: the first, when the topic is opened again.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-20 | noted and parked | the operator | "to note and park" | |

## Status and next
Parked. To open again: the proof above, then the rule.

## Links
`runs/NIGHT_20261218_MARKET_RAW_RUN.md` (stage 7, branch `night20261218-market-raw`); `runs/NIGHT_20261218_RUN.md`.
