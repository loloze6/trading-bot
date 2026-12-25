# Dig 17: could v28 trade less for the same gain?

**Answer: a little, and only with a wide band.** Leaving a coin alone until it is off by 30 % of its usual size would spare 12.5 % of v28's dollars; by 10 or 20 %, only 2.0 and 5.7 %. The line written before (more than 10 %) is passed by one band of three: the next step is asked of the study session, not run. At stake: at most 1.6 % of the account a year.
Observation, 2025-01 to 2026-08; these months gave the question and prove no answer. Counts, line and expected outcomes were committed before any figure (`band.py`). No gain of a bot with a band was computed.

**Check:** counted as the checker counts, 14.24 for v28 and 5.11 for v8, beside its 14.22 and 5.10. My first check line was wrong (days, and money never set again: 36.8 beside 14.2); corrected before reading, no other count changed.

| | v28 | v8 |
|---|---|---|
| Traded a day, % of the account | 40.0 | 14.1 |
| Cost a year at each coin's own cost (8.8 bps a side), % of the account | 12.8 | 4.5 |
| Who makes the dollars: daily, 4-hour, hourly, money set at midnight | 34, 9, 56, 1 | 66, 11, 21, 2 |
| When: 00:00 UTC, 01:00, the 22 other hours | 42, 31, 28 | 78, 1, 22 |

## 1. Small adjustments: many orders, few dollars
| Orders under, of the coin's usual size | v28: of 100 dollars (of 100 orders) | v8 | A band there would spare: v28 (2025, 2026) | v8 |
|---|---|---|---|---|
| 10 % | 3.0 (45) | 2.2 (33) | 2.0 (2.1, 1.9) | 1.0 |
| 20 % | 9.1 (56) | 7.6 (47) | 5.7 (6.0, 5.3) | 3.4 |
| 30 % | 21.2 (70) | 14.4 (57) | **12.5** (13.3, 11.5) | 6.4 |

About three quarters of v28's small dollars come from its hourly strategies. A band spares less than the small orders hold: several small steps the same way are only traded later, in one.

## 2. Undone
| Taken back by the coin's later orders within | v28 | v28's small orders (under 30 %) | v8 |
|---|---|---|---|
| 1 hour | 11.7 % | 10.0 % | 0.5 % |
| 4 hours | 18.4 % | 25.3 % | 2.8 % |
| 24 hours | 58.0 % | 70.1 % | 37.7 % |

Most of what v28 undoes within the hour is one thing: orders of 00:00 taken back at 01:00, 10 of 100 of all its dollars, half of them on 108 of 598 days. Daily strategies act at midnight; hourly ones, made to go against the move of the hour after midnight, answer at 01:00.
**This is not waste that could be seen in advance:** those orders had moved 59 bps their way in that hour, against 18 for the two costs. They are taken back BECAUSE the price moved; known only at 01:00.

## 3. What they bring (bps a dollar, the coin's next 24 hours, error; funding left out)
| Orders of | v28 before cost | v28 after its own cost | v8 before | v8 after |
|---|---|---|---|---|
| under 10 % of usual | 9.2 (5.7) | +0.6 | 0.5 (9.2) | -8.1 |
| 10 to 30 % | 7.4 (3.5) | -1.1 | 14.6 (9.3) | +6.1 |
| 30 % and more | 19.7 (7.9) | +10.8 | 17.3 (14.9) | +8.4 |

v28's small orders just pay their cost; the large ones look better, but the gap (about 12) is not beyond the errors.
Over 4 hours v28's small orders do not pay it: 0.5 (1.8) and 3.6 (1.8) before cost, the large 13.3 (3.6).

## Expected, and seen
| Expected | Seen |
|---|---|
| under 10 %: 5 to 15 % of the dollars; under 30 %: about 40 | less: 3.0 and 21.2 |
| undone within 24 h: about 40 % | more: 58 |
| small orders bring no less than large | they look like bringing less; not beyond the errors |
| a band of 10 % spares under 3 %, of 30 % about 10 | yes: 2.0 and 12.5 |

## What it would take to go on
- The prize: 12.5 % of 12.8 % = 1.6 % of the account a year for the band of 30 %, less whatever the skipped orders bring; 0.7 for 20 %, 0.3 for 10 %.
- The mark asks for 2022-24 too, and the bar-by-bar positions exist from 2025 only: the engine must first be rerun on 2022-24 for v28 (the checker put 2022 on at about ten hours).
- Finding 6 (daily closes) had 1.6 % spared at a band of 25 %: inside the day there is more to spare, as thought, but not much.

## Limits
The first day of each 4-month window and its closing hour are out. Orders are filled at the bar's close; the exchange's step and stops are left out. "Undone" and its gains are read afterwards: a description, not a signal.
