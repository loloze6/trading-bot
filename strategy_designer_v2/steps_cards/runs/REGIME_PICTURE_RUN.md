# The regime's picture (2026-11-29): which rule gives a regime that lasts? (written before the measure)

**The operator (2026-11-29):** "Go" on the amended definition (`common/regime.md`, proposed) and the picture. A regime
is the coin's own, reassessed at every bar, stable over the mid term, with a minimum and a maximum; "unknown" when it
cannot be told clearly. No model call, no engine time, **and no return read**: a rule is chosen for what a regime must
be, not for what earns.

## Purpose
One question: **which rule, read from a coin's own bars, gives states that last a month or more, seldom change and
come back, and still occur often enough to be tested?** (`common/regime.md`, requirements 3 and 4.)

## The candidates, fixed before any number is read (`topics/57_review/regime/picture.py`)
All are standard readings; lengths in days.
| Rule | The trend | Why it is here |
|---|---|---|
| T0 | today's: the 60-day return, rising above +10 %, falling under -10 %, choppy between | the baseline |
| T1 | the close against its 200-day mean: above = rising, below = falling | the usual long-trend reading |
| T2a, T2b | T1 with a band: more than 5 % (a), 10 % (b) above = rising, below = falling, inside = unknown | a doubtful bar is unknown |
| T3a, T3b | T1 confirmed: the close on the same side for 10 (a), 20 (b) days in a row, else unknown | a change must hold before it counts (the bot's regime rules already count bars in a row) |
| T4 | the 50-day mean against the 200-day mean: above = rising, below = falling | the classic slow crossing |
| T5 | aligned: close above the 50-day mean above the 200-day mean = rising; the reverse = falling; else unknown | the trend only when short and long agree |
| Rule | The agitation | Why |
|---|---|---|
| V0 | today's: the 30-day swing above the past year's median = agitated, else calm | the baseline |
| V1 | V0 with a band: above the past year's 60th percentile = agitated, under its 40th = calm, between = unknown | a doubtful bar is unknown |
| V2 | the 90-day swing against the past year's median | a slower swing |

## Read (25 portfolio coins, 2016 on; a period = consecutive days in one state)
For each rule: how long a rising and a falling period lasts (median, mean); the share of periods shorter than 10 days;
changes per coin and year; the share of days rising, falling, and unknown or choppy; the number of periods of 10 days
or more, in all and for a coin with ten years of data; the days of history the rule needs; and how often a coin's state
is the one BTC is in that day (the operator's regime is per coin: how much does it follow the market?).

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| S1 | A rule meets the definition | half of its periods last 30 days or more, few are shorter than 10 days, each state has at least ten periods for a coin with ten years of data |
| S2 | A trade-off | the rules that last have too few periods, or too many unknown days: the operator chooses on the table |
| S3 | None lasts | every rule changes within days: the requirement, or the family of rules, is to rethink |

## Reading
(after the measure)
