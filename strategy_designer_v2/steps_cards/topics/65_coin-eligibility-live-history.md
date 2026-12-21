# Topic 65: which coins can trade: the live history against the portfolio's longest warm-up

Status: answered by F4's decision (2026-12-08, topic 69: the 24 tested coins; the venue's history over the warm-up is a filter with a label, `69_choosing-the-coins.md` item 3); left: whether each of the 24 coins' Kraken history covers v8's 962-day warm-up is not recorded here  
Where: live preparation, stage 6's choice of coins (`live_preparation/00_plan.md`; F4 in `NEXT_STEPS.md`)  
Opened: 2026-12-06, by the stage 4 session, from the connectivity run on the host (v8 on 21 coins refused to start);
reframed the same day with the design session (the download fix first proposed would not let FET run)

## Question
**Should a coin be eligible only if the exchange's own history covers the portfolio's longest warm-up, or may the bot
run a strategy on some coins and not others?**

## Seen
**On the host (2026-12-06, 14:27 to 14:35 UTC):** run `connectivity_v8_21coins` (v8 on 21 coins, `paper`) refused to
start three times, then the service stopped: `data missing`, all 12 strategies on FETUSD (`journalctl -u trading-bot`).
The run went on with FET out (20 coins, 300 instances: `live_preparation/04_hosting.md`, run log).

**FET, case of the question (measured 2026-12-06):**
| | |
|---|---|
| Kraken Futures' FET perpetual (`PF_FETUSD`), hourly candles from its public chart API | 29,178 candles since 2023-03-23; **a hole from 2024-07-12 23:00 to 2024-11-28 17:00: 3,329 hours missing (about 139 days)** |
| The research's FET file (`trading-bot/local_data/kraken_FETUSD_1h.csv`, spot, to 2025-12-31) | **no hole**: the research tested FET on data the futures market does not have |
| v8's longest warm-up | 962 days: from about 2024-04-18 today, so the hole is inside it |
| When FET would cover it | 962 days after the hole's end: **about 2027-07-18** (today the history after the hole is 738 days) |
| The other 20 coins of the run | no hole over the 2.6 years (23,112 candles each since 2024-04-17) |

**The rule today (`02_warm_up.md`, the operator 2026-12-03):** each instance is warmed with exactly 2 × `required_bars`
before its first bar; **any instance not warmed: the run refuses to start**, naming each. So one coin that cannot warm
its longest strategy stops the whole portfolio. "Leaving one not-warmed pair out instead of refusing the run" is parked
there.

**A detail of the download (`live/kraken.py`, `fetch_completed_candles`):** it pages through Kraken's 2,000-row limit
and stops at the first empty page, so a hole longer than 2,000 hours ends the history: here all 12 FET strategies were
refused, even the shortest (a warm-up of about 4 months, after the hole). Continuing past an empty page would make the
refusal list exact (only the strategies whose window holds the hole) but **would not let FET run**: its 962-day
strategy still cannot warm, and the run refuses on any instance not warmed. It is therefore not a fix of its own; it
matters only if option B below is chosen.

## Why it matters
The coin choice of stage 6 must know, before a start, which coins the bot can warm on the exchange it trades: a coin the
research tested on spot data may not be tradable on futures, and today one such coin refuses the whole portfolio.

## Options
| Option | Gain | Risk |
|---|---|---|
| **A. A coin is eligible only if the exchange's own hourly history covers the portfolio's longest warm-up, without a hole** (checked before the coins are chosen, like the 21 fully tested coins of stage 3) | one rule, the one in force (`02_warm_up.md`); every strategy runs on every coin, as the research's rule 6 combines them | a coin waits for its history (FET: until about 2027-07-18) |
| B. The bot runs a strategy on the coins where it can warm, and not on the others | FET's short strategies could trade now | the portfolio traded is no longer the one combined and tested (each coin's slice holds fewer strategies); the parked option of `02_warm_up.md` to reopen; the download's stop at a hole to fix first |

Recommended: **A**. It keeps the bot trading the portfolio the research tested, by the rule already agreed; FET is then
out of stage 6's coins until its futures history covers 962 days.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-06 | The connectivity run on 20 coins, FET out | the operator ("go") | the run tests the bot's connection and records, not FET | fixing the download first: it would not let FET run (the design session, the same day) |
| 2026-12-06 | The download fix withdrawn as a fix of its own; the question joins the coin choice (F4) | the design session, after the operator's question "if it does not change the warm-up, what's it for?" | the refusal holds whatever the download does | |

## Status and next
Open: decided with stage 6's choice of coins (F4).

## Links
`live_preparation/04_hosting.md` ("The connectivity run (log)", findings); `live_preparation/02_warm_up.md`;
`live_preparation/03_bot_parameters.md` ("Values, for later": the coins); `trading-bot/live/kraken.py`
(`fetch_completed_candles`).
