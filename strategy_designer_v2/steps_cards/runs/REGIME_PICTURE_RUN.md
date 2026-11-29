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

---

# Second round (2026-11-29, written before the measure)

**The operator (2026-11-29):** no concrete duration in the definition (it depends on the trading timeframe; daily
first). "What about simply extending the SMA length? If it brings complexity I follow your rule." Keep the same notion
as before: calm and agitated (a second round), and choppy.

## Purpose
Three questions, on stability alone (**no return read**, same coins, same reading as the first round):
1. **Does a longer length alone give a regime that lasts?** (the simplest change: no new mechanism)
2. **Which reading of "choppy" gives a sideways state that lasts and is not just the passage between two trends?**
3. **Does the trend's lesson (a change must hold, or two slow reads) make the agitation last?**

## The candidates, fixed before any number is read (`topics/57_review/regime/round2.py`)
| Rule | What it is | Question |
|---|---|---|
| T6a, T6b | the close against its 300-day (a), 400-day (b) mean | 1 |
| T7a, T7b | today's rule, longer: the 200-day (a), 365-day (b) return; rising above +10 %, falling under -10 %, choppy between | 1 |
| T3c | T3b, its unconfirmed days named **choppy**: the close has crossed its 200-day mean within the last 20 days (a coin that keeps crossing its long mean has no direction); unknown = not enough history only | 2 |
| T4c | T4 with **choppy** when the 50-day and the 200-day means are within 5 % of each other | 2 |
| V3 | today's agitation (30-day swing against the year's median), the same side 20 days in a row, else unknown | 3 |
| V4 | the 90-day swing against the year's median, the same side 20 days in a row, else unknown | 3 |
| V5 | the 90-day swing against the 365-day swing: above = agitated, below = calm | 3 |
For T3c, also: the share of choppy days that are a plain passage (one crossing, then the new side holds: 19 days
between a rising and a falling period) against real sideways stretches.

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| L1 | A longer length is enough | T6 or T7: half the periods last a month or more, few under 10 days: take it, it is the simplest |
| L2 | It is not | T6, T7 still change within days: the rule needs "held N days" (T3) or two means (T4) |
| C1 | A choppy state that stands | its periods last (median well above the passage's 19 days) and most choppy days are not passages |
| C2 | Choppy is mostly the passage | then it is "unknown" under another name: say so |
| A1 | The agitation lasts | V3, V4 or V5: half the periods a month or more, each state ten periods for a ten-year coin |
| A2 | It does not | the agitation is by nature short: the operator decides what it is in the regime |

## Reading of the second round
(2026-11-29, about 23:30 Paris; `topics/57_review/regime/round2.csv`; 25 coins, 2016 on; no return read)

**Outcome: L2 (a longer length alone is not enough), C1 (a choppy state stands), A1 (the agitation lasts once held).**

| Rule | A period lasts, median days (mean) | Periods under 10 days | Changes per coin and year | Share of days | Periods of 10 days or more, a ten-year coin |
|---|---|---|---|---|---|
| T6a close against its 300-day mean | rising 4 (33), falling 4 (41) | 64 % | 9.7 | 44 / 56 | 15 \| 19 |
| T6b close against its 400-day mean | 4 (38), 3 (49) | 67 % | 8.3 | 43 / 57 | 14 \| 16 |
| T7a today's rule on 200 days | 3 (30), 4 (29), choppy 2 (4) | 67 to 88 % | 21.3 | 43 / 44 / 13 | 18 \| 14 \| 16 |
| T7b today's rule on 365 days | 4 (50), 4 (52), choppy 2 (5) | 64 to 89 % | 12.9 | 45 / 47 / 8 | 9 \| 15 \| 11 |
| **T3c 200-day mean held 20 days, else choppy** | **rising 51 (81), falling 54 (103), choppy 24 (30)** | 14 %, 14 %, 1 % | 5.8 | 32 / 43 / 25 | 12 \| 10 \| 27 |
| T4c 50 against 200-day mean, choppy within 5 % | 89 (116), 126 (157), choppy 14 (21) | 5 %, 5 %, 28 % | 4.5 | 39 / 48 / 13 | 12 \| 9 \| 17 |
| V3 30-day swing held 20 days | agitated 17 (33), calm 36 (51) | 13 %, 17 % | 10.7 | 25 / 38 / 37 unknown | 24 \| 24 |
| **V4 90-day swing held 20 days** | **agitated 69 (83), calm 86 (113)** | 12 %, 10 % | 5.7 | 32 / 49 / 20 unknown | 13 \| 15 |
| V5 90-day swing against 365-day swing | 27 (55), 27 (99) | 37 % | 4.6 | 36 / 65 | 14 \| 17 |

- **A longer length alone does not make the regime last** (T6, T7: still 3 to 4 days, two thirds of the periods under
  10 days). The length is not what makes it flip: the price sits near its mean (or near the 10 % line) and crosses it
  day after day, whatever the length. The longer the mean, the fewer the crossings a year (11.4 at 200 days, 8.3 at
  400), but each still comes as a burst of short periods.
- **Choppy stands under T3c:** "the close has crossed its 200-day mean within the last 20 days". 25 % of days, a
  period lasts 24 days (median), and only 18 % of choppy days are the plain passage from a rising to a falling regime
  (or back): the other 82 % are stretches where the coin keeps crossing its mean, which is what a sideways market is.
  T4c's choppy is weaker (14 days, 28 % of its periods under 10 days).
- **The agitation lasts once it is asked to hold, on the slower swing** (V4: 69 and 86 days, 13 and 15 periods for a
  ten-year coin, 20 % of days unknown). The 30-day swing held (V3) does not: 37 % of days unknown, agitated 17 days.

**Step back: what one change would a practitioner make?** One mechanism for both elements: **a state counts once it
has held 20 days in a row.**
- The trend (T3c): close above its 200-day mean for 20 days in a row = rising; below for 20 days in a row = falling;
  otherwise choppy.
- The agitation (V4): 90-day swing above the past year's median for 20 days in a row = agitated; under it for 20 days
  in a row = calm; otherwise unknown.
- Unknown also when the history is too short (220 days for the trend, 475 for the agitation; today's agitation needs
  395).
Not tested here, and to be proven at the build: that the bot's config expresses both (see the note to the operator).
