# Topic 80: a record column added after a live session started

Status: decided 2026-12-21 (option A); being built  
Where: the live bot's nightly replay proof (`live_preparation/`, stage 6), every change that adds or reshapes a record column  
Opened: 2026-12-21, by the designer, from the live session's check of master `15e3bdc3355` for the host (run log `0a0f43c3114`
on `live-prep-hosting`)

## Question
**When the bot's code adds a column to a strategy's record, how does the nightly proof still say, byte for byte, that
a live session written by the older code is right?**

## Seen
- 2026-12-21, the live session, on the host's exact files, the same recorded candles, old code (`c1e526370a3`) against
  new (`15e3bdc3355`): orders, account and money byte-identical; the 360 records identical except one added column,
  `holding_target_allocation` (`dc6078566e4`, 2026-12-14: "record the target after the holding period", added for
  the reasoning layer's why). The hourly paper and live path: the same, 12 records differ by that column only.
- So "v8's files identical" (sessions B and C, night of 2026-12-18) holds for decisions and money; it did not hold byte
  for byte on the records, because their base already had the column.
- The nightly proof compares a **stopped** session byte for byte with today's engine: a session written before the
  column existed would read as broken every night after the update (a false alarm).
- For this update the live session needs no code: `stop_keep`, the replay proof by hand on the old code (session_01
  proven and stopped), then the pull and the reboot.

## Why it matters
Every later change that adds or reshapes a record column would raise a false "broken" on the live bot, or tempt a
looser check.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. A stopped session is replayed with the code of its own commit (`session.json`'s commit), byte for byte | the proof stays exact: "the code that ran gives the same files" | the host keeps or fetches that commit's code for the replay (a checkout per old commit) |
| B. A session whose commit differs from the running code is compared like a running one (the common columns, the decision columns required) | no old code needed | the proof becomes looser for those sessions: a changed column it does not compare is not seen |

Recommended (the designer): **A**, because it keeps the one rule of the proof (byte for byte, the code that ran),
and needs no list of columns to ignore.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-21 | option A: a stopped session is replayed with the code of its own commit, byte for byte | the operator ("B, C, E recommendation": the designer's recommendation) | the proof keeps its one rule; no list of columns to ignore | B (compare like a running session): a column it does not compare is not seen |

## Status and next
The operator's choice; the live session builds it in `live_preparation/` (its card).

## Links
`live_preparation/06_live.md` (run log `0a0f43c3114`, branch `live-prep-hosting`); `dc6078566e4`.
