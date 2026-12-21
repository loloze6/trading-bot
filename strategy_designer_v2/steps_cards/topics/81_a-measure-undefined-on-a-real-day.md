# Topic 81: a measure undefined on a real day

Status: decided 2026-12-21 (option A); being built  
Where: the components' real-data check (`trading-bot/tests/component_harness.py`) and the components that divide by a day's activity  
Opened: 2026-12-21, by the designer, from session C's harness fix (`runs/C1221_HARNESS_GAPS_RUN.md`, "found, not changed")

## Question
**When a measure has no meaning on a real day (a share of zero trades), does the component give no value, as topic 77
decided for a missing history?**

## Seen
- Session C, 2026-12-21, the real-data check on every built component that reads a feed file: three fail today, with
  every input present, the same before and after the harness fix:
  - `PerpBuyShareComponent` and `LiquidationShareComponent`, 22 coins at default settings: on days the coin's perpetual
    traded nothing, the share is 0 / 0 (e.g. ALGOUSD 2022-09-03);
  - `OpenInterestChangeComponent`: CFXUSD and PAXGUSD, 2 days each.
- A rebuild of any of the three would fail the check.

## Why it matters
Topic 77 decided "no value, never 0" for a calculation without its history; a share of nothing is the same case in
spirit (no meaningful value), but the rule does not name it, so the check and the components disagree.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. A measure undefined on a real day (a division by zero activity) gives no value; the bot holds that bar and counts it (topic 77's path); the check allows it where the denominator is zero | one rule with topic 77; the three components pass | none measured; those days are rare |
| B. Such a day gives a chosen value (0 or the last value) | no hold | a chosen value is a guess the strategy acts on |

Recommended (the designer): **A**.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-21 | option A: a measure undefined on a real day (0/0) gives no value; the bot holds that bar and counts it | the operator ("B, C, E recommendation") | one rule with topic 77 | B (a chosen value): a guess the strategy acts on |

## Status and next
The operator's choice; session C builds it.

## Links
`runs/C1221_HARNESS_GAPS_RUN.md`; topic 77.
