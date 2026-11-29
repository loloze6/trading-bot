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
(2026-11-29, about 22:20 Paris; `topics/57_review/regime/picture.csv`; 25 coins, 2016 on; no return read)

**Outcome: S1 for the trend (two rules meet the definition), S3 for the agitation (none of its three rules lasts).**

The trend (rising | falling):
| Rule | A period lasts, median days | Mean days | Periods under 10 days | Changes per coin and year | Days rising / falling / unknown | Periods of 10 days or more, a ten-year coin | History needed |
|---|---|---|---|---|---|---|---|
| T0 today's (60-day return) | 3 \| 4 | 16 \| 16 | 69 % | 35.2 | 37 / 40 / 22 (choppy) | 29 \| 28 | 60 days |
| T1 close against its 200-day mean | 4 \| 4 | 28 \| 35 | 66 % | 11.4 | 44 / 56 / 0 | 15 \| 16 | 200 |
| T2a, with a band of 5 % | 4 \| 4 | 25 \| 32 | 65 % | 22.2 | 39 / 50 / 10 | 18 \| 17 | 200 |
| T2b, with a band of 10 % | 3 \| 4 | 20 \| 28 | 68 % | 23.4 | 34 / 44 / 21 | 20 \| 18 | 200 |
| **T3a, confirmed 10 days** | **37 \| 36** | 69 \| 86 | 23 % | 7.7 | 37 / 48 / 15 | 13 \| 14 | 210 |
| **T3b, confirmed 20 days** | **51 \| 54** | 80 \| 103 | **14 %** | 5.8 | 32 / 43 / 24 | 12 \| 10 | 220 |
| T4 50-day mean against 200-day mean | 100 \| 136 | 134 \| 163 | 4 % | 2.3 | 46 / 54 / 0 | 12 \| 9 | 200 |
| T5 aligned (close, 50-day, 200-day) | 5 \| 6 | 15 \| 17 | 62 % | 26.2 | 24 / 33 / 43 | 26 \| 24 | 200 |

- **Today's rule fails the definition** (3 to 4 days, 69 % of its periods under 10 days), and **a long mean alone does
  not repair it** (T1: 4 days): the close crosses its mean back and forth. A band does not help either (T2).
- **What makes a regime last is asking the change to hold** (T3: 10 or 20 days in a row on the same side) **or reading
  two slow means** (T4). Three rules pass "half the periods last a month or more":
  - T3a: 37 days, but 23 % of its periods are under 10 days;
  - **T3b: 51 to 54 days, 14 % under 10 days, 12 rising and 10 falling periods for a ten-year coin, 24 % of days
    unknown;**
  - T4: 100 to 136 days, almost no false change, but 9 falling periods for a ten-year coin (the definition asks 10),
    and no unknown state: it names a regime on every day, the doubtful ones included.
- **No rule here has a "choppy" (sideways) state:** with a long mean a coin is above, below, or not clearly either
  (unknown). Today's rule calls 22 % of days choppy.
- **A coin's regime mostly follows BTC's:** 83 % of the days where both are named (T3b). The regime is per coin, and
  it carries the market.
- **No data is lost:** every rule needs 220 days at most; today's agitation already needs 395.

The agitation (agitated | calm):
| Rule | Median days | Mean days | Periods under 10 days | Changes per coin and year |
|---|---|---|---|---|
| V0 today's (30-day swing against the year's median) | 12 \| 11 | 25 \| 32 | 47 % | 12.5 |
| V1, with a band | 10 \| 9 | 21 \| 26 | 50 % | 23.6 |
| V2, 90-day swing | 10 \| 17 | 46 \| 64 | 46 % | 6.5 |
None lasts a month. The trend's lesson (a change must hold) was not among the agitation's candidates.

**Step back: what one change would a practitioner make?** For the trend, **T3b: the close on the same side of its
200-day mean for 20 days in a row; else unknown.** It meets the three requirements, it has the "unknown" the operator
asked for, and the bot's regime rules already count bars in a row (to be proven when it is built). For the agitation,
two honest choices: a second round with the same idea (a swing above or under the year's median for 20 days in a row),
or leaving the agitation out of the regime until it is shown to matter. And the "choppy" state: whether a sideways
market is a regime of its own, or simply "unknown".
