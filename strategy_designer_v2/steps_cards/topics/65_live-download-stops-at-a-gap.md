# Topic 65: the live download stops at a gap in the exchange's history

Status: open  
Where: the bot (`trading-bot/live/kraken.py`, `fetch_completed_candles`); live preparation, stage 4 (`live_preparation/04_hosting.md`)  
Opened: 2026-12-06, by the stage 4 session, from the connectivity run on the host (the run on 21 coins refused to start)

## Question
**When the exchange's hourly history has a hole, does the bot still fetch everything after it, so that each strategy on
that coin is judged on its own warm-up, rather than every strategy on the coin being refused?**

## Seen
**On the host (2026-12-06, 14:27 to 14:35 UTC):** run `connectivity_v8_21coins` (v8 on 21 coins, `paper`) refused to
start three times, then the service stopped: `data missing`, all 12 strategies on FETUSD, "no candles from the exchange
from" their warm-up start (from 2024-10-07 for the longest to 2026-08-08 for the shortest; `journalctl -u trading-bot`).

**Kraken Futures' FET perpetual (`PF_FETUSD`), hourly candles read from its public chart API (2026-12-06):**
| | |
|---|---|
| History | 29,178 candles, from 2023-03-23 14:00 to today |
| The hole | **from 2024-07-12 23:00 to 2024-11-28 17:00: 3,329 hours missing (about 139 days)** |
| The other 20 coins of the run | no hole over the 2.6 years of v8's warm-up (23,112 candles each since 2024-04-17) |
| The research's FET file (`trading-bot/local_data/kraken_FETUSD_1h.csv`, spot, to 2025-12-31) | **no hole** (no gap over 24 h): the research tested FET on data the futures market does not have |

**Why every FET strategy was refused (the code, `live/kraken.py`):** the paper run fetches one hourly history per coin,
from the longest warm-up's start (`02_warm_up.md`; v8's longest needs 962 days, so from about 2024-04-18). The
download pages through Kraken's 2,000-row limit and **stops at the first empty page**: the page from 2024-04-18 returns
2,000 candles (to 2024-07-10 07:00); the next one, starting at 2024-07-10 08:00, holds 64 candles up to the hole's
start; the one after starts inside the hole and spans 2,000 hours that all fall in it: empty, so the loop stops. The
history ends at 2024-07-12, and every FET strategy, even the shortest (a warm-up of about 4 months), finds no candle
after its warm-up's start. A hole shorter than 2,000 hours would have been crossed (the next page would have held
candles); a longer one cuts everything after it, silently but for the refusal it causes.

## Why it matters
A gap in one coin's past refuses even strategies whose warm-up starts after the gap, so a coin can be lost to the bot for
a reason that is not its own data's: the rule of `02_warm_up.md` (each instance judged on its own warm-up) is not the one
applied.

## Options
| Option | Gain | Risk |
|---|---|---|
| **Continue past an empty page, up to `now`**: an empty page moves the cursor by the page's span instead of stopping | each instance then checks its own warm-up as today (`02_warm_up.md`): refused only if its window holds the gap; one rule for every coin | shared code: a proof on fixed inputs first (a fake exchange with a hole longer than a page; the files of a run without a hole unchanged) |
| Leave it; drop such coins by hand | no code change | a coin refused for a reason that is not its own; found only at a start, on the host |

Recommended: **continue past an empty page up to `now`**. It applies the rule already agreed (each instance on its own
warm-up) instead of a rule nobody chose (the first hole ends the history).

**What it would change for FET:** the strategies whose warm-up starts after 2024-11-28 would start; those whose window
holds the hole would still be refused (their warm-up is not covered). With v8's warm-ups (from about 4 months to 962
days), the cut-off is a warm-up of about 740 days today. Whether FET is traded at all is stage 6's choice of coins
(F4): the research tested it on spot data without the hole.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-06 | The connectivity run on 20 coins, FET out | the operator ("go") | the run tests the bot's connection and records, not FET; the fix waits for its own proof and go | fixing the download first: a day or more of delay for a coin the run does not need |

## Status and next
Open. Next: the fix and its proof on the working branch, then the operator's go (shared code, CLAUDE.md). Linked from
`NEXT_STEPS.md` (F6, by the design session).

## Links
`live_preparation/04_hosting.md` ("The connectivity run (log)", findings); `live_preparation/02_warm_up.md`;
`trading-bot/live/kraken.py` (`fetch_completed_candles`); stage 6's choice of coins (F4).
