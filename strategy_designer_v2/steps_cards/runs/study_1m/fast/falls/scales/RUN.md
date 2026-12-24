# Dig 7 (4) and (5): shared falls at other scales, how large, and the judge of a lead (2026-12-24)
Observation to 2026-08-31, one vote an event, bought at an hour it can be known. Rules in the headers of `scales.py` and `once.py`, committed before their figures. Binance spot, 25 coins most traded at the time, dead ones in.
State used: at least 2 in 3 of the coins fell over L hours, with moves above the 80th percentile of the year before (the design session's, at any length). It is a plainer one than `cells/LIST.md`: other falls, 16 a year.

## In three lines
1. **At smaller scales no return is shown: 0 of 22 passes, and even at no cost none is 2 errors above 0 since 2022.** What is measured is at most a small return under an unchanged cost. No road from 16 times a year to many a month here.
2. My lead (fast falls come back more) meets its written condition by a hair: +249 ± 123 bps, 2.3 of 100 by luck. It is weak, not proven.
3. No size makes it large: on 3 coins, one account each time, +10 % a year seen, with a 38 % fall.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **The return of a shared fall shrinks with its scale; the cost does not** | since 2022, over 2 in 3 of the coins, held as long as the fall, bought an hour later, before cost: 1 h 0 ± 3 bps, 2 h +6 ± 5, 4 h +12 ± 9, 6 h +16 ± 14, 12 h +30 ± 30, 24 h +61 ± 59; cost in and out 19 to 32 | 2018-21: +10, +7, +7, -18, -116, +216 | measured: a smaller fall leaves less to come back; the fee does not shrink | nothing above cost at 2 errors at any scale; not even its sign to 2021 at 6 and 12 h | the operator's fractal idea: the averages rise with the scale, as a repeated shape would, but none under 24 h is told from 0 | `scales.py`, `tables/scales.csv` |
| Shared by a third to two thirds: nothing above cost | 24 h: +29 ± 35 since 2022, +46 ± 54 before; 1 to 12 h: -10 to +29 | 2018 to 2026 | - | all 11 cells | wait for nearly all | `scales.py` |
| Falls made half or more in their last 4 hours come back more: **weak** | each moment once, falls the lead was not found on: fast +391 ± 94 (51), slow +142 ± 79 (73): gap **+249 ± 123**; 2.3 of 100 by dealt labels | Kraken before 2018-09 +137 ± 316; plainer falls since +243 ± 106; coins 26 to 75 +87 ± 187 | guess: a rush ends sooner than a slide | falls of 3 % or more only: +194 ± 142 (8.6 of 100 by luck). First count said 262 ± 104: **42 of 63 falls of one judge were in the other, counted twice** | look at it in each new fall | `once.py` |
| What the lead would be worth | our 25 coins from 2022, own costs, an hour later: fast +136 ± 85 net, 6.4 a year; slow -26 ± 76, 9.4 a year | fast by year: -112, +135, +396, +322, -84 | - | 2022 and 2026 again below 0 | 0.024 % of the account a day | `once.py` |
| **How large: the coin choice helps little, the size not at all** | net a fall: all coins +40 ± 57, the 6 that move most for their cost +65 ± 67, the 3 +79 ± 72 | 74 falls from 2022; by year on 3 coins -121, +123, +177, +189, -241 | measured | without its 5 best falls: -16, -13, -5 | - | `scales.py` |

## The two factors, best cells
| | Net a dollar traded | Accounts traded a day | % a day |
|---|---|---|---|
| 12 h fall, over 2 in 3, held 24 h | 30 bps (net 59 ± 36 a fall; -23 a fall to 2021) | 0.20 | 0.058 |
| 24 h fall, over 2 in 3, held 24 h | 19 bps (38 ± 59 a fall) | 0.09 | 0.017 |
| 1 h fall, over 2 in 3, held 1 h | -12 bps | 1.34 | -0.16 |

Trading 15 times more often (1 hour against 24) turns +0.02 % a day into -0.16 %.

## Worst cases, bought on the 3 coins, 2022 to 2026-08
| Size, accounts each time | 0.25 | 0.5 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| A year | +3 % | +6 % | +10 % | +14 % | +9 % |
| Worst fall, seen inside the holdings | 11 % | 21 % | 38 % | 65 % | 82 % |

Worst single fall: -15.5 % at the sale, -20.8 % on the way. From 2 accounts on, more size adds almost nothing but the fall.

## What the counts disagree on
| One vote a fall, next 24 h, from 2022, before cost | bps |
|---|---|
| design session, coins alive in 2026 | +119 ± 48 |
| `cells`, coins of the time, forecast of size | +163 ± 89 |
| here, coins of the time, plainer state, an hour later | +61 ± 59 |

The same idea, three honest ways: 60 to 160 bps. The settings weigh as much as the fact.

## At which cost in and out would each scale have earned? (no new cell: the gain before cost IS that cost)
Over 2 in 3 of the coins, held as long as the fall, bought an hour later, 2022 to 2026-08:
| | 1 h | 2 h | 4 h | 6 h | 12 h | 24 h |
|---|---|---|---|---|---|---|
| Earns if in and out cost less than, bps | 0 | 6 ± 5 | 12 ± 9 | 16 ± 14 | 30 ± 30 | 61 ± 59 |
| Its distance from 0, in errors | 0.0 | 1.2 | 1.3 | 1.2 | 1.0 | 1.0 |
| To 2021, before cost | +10 ± 5 | +7 ± 8 | +7 ± 15 | -18 ± 24 | -116 ± 50 | +216 ± 88 |
| Paid today | 19 to 32 | | | | | |

**A cheaper venue does not open these scales on this evidence:** at 5 bps in and out, 2 h would leave +1 ± 5, 4 h +7 ± 9, 6 h +11 ± 14, 12 h +25 ± 30 a fall, and 6 and 12 h lost to 2021.

## Is the 4-hour shared fall the real one, and the 24-hour one its shadow? No, the other way round (`shadow.py`)
Next 24 h, bought an hour later, before cost, at the first hour of each kind (an ordinary day: +19 to 2021, -11 since):
| | 2018-21 | 2022-26 | All |
|---|---|---|---|
| 4 hours shared, 24 hours not | +24 ± 42 | +1 ± 27 | **+10 ± 23** (419 events) |
| 24 hours shared, 4 hours not | +192 ± 67 | +92 ± 60 | **+137 ± 45** (138) |
| both at once | +248 ± 98 | +121 ± 67 | +182 ± 58 (118) |

A sharp fall of 4 hours inside a day that is not down does nothing. A day's fall comes back with or without a sharp end; the sharp end adds +45 bps, within the error. The last two lines share falls (one fall can give an event to each), so they are not two proofs.

## Not looked at
Scales under an hour (`calm` B16: the bounce within the hour since 2022); falls longer than a day; waiting orders inside the fall (`limits`).

## Does agitation split the other scales too? (`shaken.py`, `tables/shaken.json`)
Asked by the study session: is "the market comes back after a fall when it was already agitated" a fact about falls, or about the 39 agitated moments it was seen on? Eight cells, same definition of agitation, one vote an event, bought an hour later, held 24 h. Written before: it must hold in at least 4 of 8, on moments nobody had read.

**Answer: no. 0 cells of 8 hold on moments nobody had read.** (Luck, agitation read at another time: 0.18 on average.)

Gap in the next 24 h, more agitated less less agitated, bps (gap ± error):

| Fall, shared by over 2/3 of the coins | Unread moments, 2018-21 | 2022-26 | All years | Every moment, all years |
|---|---|---|---|---|
| 2 h | +65 ± 62 | +61 ± 40 | +61 ± 34 | +86 ± 32 |
| 4 h | +62 ± 95 | +70 ± 49 | +69 ± 45 | +87 ± 40 |
| 6 h | +158 ± 134 | +67 ± 59 | +93 ± 57 | +116 ± 51 |
| 12 h | +314 ± 186 | +53 ± 90 | +129 ± 82 | +200 ± 72 |

Shared by 1/3 to 2/3 of the coins (all years, unread): -7 ± 30, +7 ± 33, 0 ± 39, +76 ± 57: nothing.

- Over 2/3, the sign is right in both halves at the four scales, but the four scales read largely the same falls: this is close to one observation, not four. On every moment the four hold (as many by luck: 0.4 of 100), but those moments include the ones the idea was first seen on: not a proof.
- Frequency is not given back: since 2022 on unread moments, after agitation, the 24 h pay +19 ± 34, +47 ± 40, +67 ± 49, +97 ± 77 before 19 to 32 of cost. None is shown to be above its cost.
- **Repair.** The first run left out the events within 48 h of a listed moment on BOTH sides. That uses the future: a small fall that goes on becomes a listed moment, and was taken out, so what stayed had risen. It gave 1 cell of 8, same answer, with levels too good (up to +484). Now only the 48 h before are left out. The luck count on every moment was added in the same repair.
