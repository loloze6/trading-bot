# The path to live, tested on real cases (2026-12-21)

**Purpose:** does each stage of `../common/path_to_live.md` give one clear answer on known cases, and would it have caught v27's
faults before the choice? No expected outcome was written before; some measures shaped the card (stage 4's rule, the place of
stage 3's backtests), so an independent review is asked of the next designer session.

| Stage | v27 | v24 | Reading |
|---|---|---|---|
| **1. Entry** (all 290 candidates) | 36 of its 37 strategies ENTER; 022-04 STAYS OUT (1,880 days needed; the youngest live coin, INJ, has 1,342 on Kraken, on 2026-12-07; 23 of the 24 coins read) | - | **283 enter, 7 stay out:** 4 for their history (1,880 days; the next longest needs 962), 3 for their data (the number of trades, not fetched live). v27's fault is caught before the build |
| **2. Build** | v27 could not have been built with 022-04: a new version (v28) | - | not run: nothing is implemented |
| **3. Choice** | **no answer: 200 strategy-coin pairs missing** (140 on XLM, SOL, UNI, LINK, SHIB; 60 on others, its hourly and 4-hour strategies mostly). On the 19 research coins, with their 60 gaps: +65.4 % against +43.8 %; from 2022, +39.2 % against +23.9 %: would be BETTER | 23 pairs missing. On the 19 coins: +41.8 % against +43.8 %; from 2022, +23.2 % against +23.9 %: would be **KEEP LIVE** | the stage says yes to one and no to the other; the missing backtests are seen before the answer |
| **4. Final test** | +0.64 % over 110 days; its worst 10 % starts at -0.2 %: would be CONFIRMED | not reached | read on the 25 research coins |
| **5. Go-live** | not run. The next designer session's first measures: the file loads; about 1.4 GB of memory estimated | - | - |

**Corrected by the review (`PATH_TO_LIVE_REVIEW_RUN.md`):** the "10 %" below is true by construction; measured without hindsight, that rule
rejects a sound version 1 time in 5. The card now reads its bar in the replay without hindsight. The youngest live coin is SHIB (1,300 days), not INJ.

## Stage 4's rule, first calibration (2016 to 2026-08-31, 25 coins)
How often each rule would have rejected these versions in their own past, over 110 days:
| Rule | v8 | v27 |
|---|---|---|
| return under holding the coins | 51 % | 53 % |
| Sharpe under holding's | 28 % | 20 % |
| return in its own worst 10 % (the card's) | 10 % (17 % from 2022) | 10 % (18 %) |
How often the card's rule catches a version whose edge is gone (same swings, average return 0; drawn in blocks of 10 days):
| Days | v8 | v27 |
|---|---|---|
| 60 | 41 % | 46 % |
| 110 | 46 % | 50 % |
| 180 | 50 % | 58 % |
| 365 | 63 % | 81 % |
Half the edge gone: about 1 in 4 at 110 days.

## What the test corrects
- The rule written the same evening ("must beat holding the same coins", `combine/card.md`, "Which version trades") is unsound: v27
  passed it because the coins fell. To be replaced by this card if adopted.
- The missing backtests are 200, not about 140. They come after the build, for the strategies held only, not before.

Rerun: stage 1, `path_to_live_test/stage1_entry.py`; stages 3 and 4, the review's `path_to_live_review/measure.py`.
