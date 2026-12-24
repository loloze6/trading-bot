# Dig 3, `cells`: the net gain a dollar, cell by cell, and why (2026-12-24, first map 11:55 Paris)
Observation of 2022-01 to 2026-08 (rules 19 to 21): facts, not verdicts. **These years prove nothing alone**: what is named here was seen first. Prices: Binance spot, hourly; each coin's own cost of each year (`spread/by_coin.csv`); 2.8 million
trades of 118 effects (the 106, learning, the bot's 11 hourly strategies). Proof of the build: the 106 give back their published Sharpe of 2022-24 within 0.01 (`tables/proof.json`). Each step's questions were committed before its figures.

## The answer in five lines
1. By hour, side, size of move and coin together, **luck makes the good cells**: 219 good ones of 8,512, where days dealt at random give 248.
2. One situation stands out, seen by 4 sources apart: **buying, when a large move is expected, on a coin that moves a lot for its cost.**
3. Why: **a fall comes back rather when nearly all coins fall together**, and it is the market that comes back, not the coin. **Corrected the same day, section "Every shared fall": one vote a fall gives +125 ± 60 bps in 24 hours, not +236 ± 68, and nothing in the hard years 2022 and 2026.**
4. A good cell is not reliably good the year after: 2 years of 4.
5. The two factors: the best thing watched makes 5 to 9 bps net a dollar on 1.4 to 2.6 accounts traded a day: **0.13 to 0.15 % a day**, and 0.04 to 0.05 without its 10 best days. 2 % a day needs 13 times that.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **Falls come back only when shared** (SIZE CORRECTED BELOW: these figures give one vote to each hour, so long falls speak up to 100 times). Next 24 h of coins that fell over 24 h while a large move is expected, by the share of coins doing so | under 1 in 10: +40 ± 21 bps; 1 in 10 to 1 in 3: -5 ± 25; 1 in 3 to 2 in 3: +76 ± 41; **more: +236 ± 68**. Before cost (about 19 to 32 in and out) | Our 25: 2024 +195, 2025 +232, 2026 +246 (7 blocks of 3 days only); 2022 and 2023 had no such moment on these coins. 50 other coins: +232 ± 97 (2022 +107 ± 202, 2023 +415, 2024 +287) | Measured: +222 is the market's, +14 ± 5 the coins' own. Guess: forced sellers hit everything at once, and stop at once | 655 hours, 63 blocks of 3 days in 56 months: about one moment a month. The other coins fell at the same moments: not a second proof. 1 in 3 to 2 in 3: -142 ± 133 in 2026 | WHEN to hold the market after a fall; when not to buy a coin that falls alone. For `rise` (Dig 1) and `crash` | `together.py` |
| After a RISE with a large move expected, nothing goes on | next 24 h: -101 ± 57, +11, +66, -23, +3 bps | 2022 to 2026, our 25; other coins -157 ± 42, +16, +14 | not measured | 2024 rose with everything | do not chase | `why.py` |
| **Learning adds something of its own there**, beyond the state | purchases held 72 h or less, a dollar in, more than the state gives: +36 ± 25, +49 ± 17, +69 ± 15, +55 ± 31, +26 ± 33 bps | above 0 in each of the 5 years; 23 coins of 25 above 0 net | guess: it picks the hour inside the fall | 10 days of 1,000 make 55 % of it; weakest in 2026 | the state as a condition for it; its rule was read already: on new days only | `why.py` |
| Its purchases earn more, the more coins share the state | net a dollar traded: 9 ± 7, 7 ± 6, 17 ± 9, **46 ± 13** bps | all years together, 7,468 trades | the fact above | 1,674 of the 2,495 trades of the last class are of 2024 | as above | `together.py` |
| Selling when a large move is expected loses | all sources: -26 ± 7 bps net a dollar | 2022 to 2026: -9, -36, -31, -30, -12 | they sell into the return | learning's own sales do not lose (+5 ± 6) | side | `why.py` |
| **The hour of the day adds nothing** to these effects | good cells with the hour: 219; dealt days 248 (95 of 100 under 283). Without the hour 61; dealt 46 (under 58) | all | luck | - | drop the hour | `map.py` |
| A coin that moves more for its cost gives fast rules little more before cost; it mostly pays less | `hours`, before cost, MOVE small to large: 2022 0.6 to 3.9 bps, 2023 2.7 to -0.4, 2024 -5.0 to 4.9, 2025 -3.0 to -0.8, 2026 -0.6 to -1.9 | our 25 | measured | - | choose coins by cost for fast rules; expect no more signal | `factors.py` |
| **The bot's hourly trades by expected size: no longer true from 2025** | net a dollar, largest fifth: +79 ± 62, +31 ± 20, +28 ± 23, then **-32 ± 46, -21 ± 33** bps | Sharpe over the 5 years, small to large: -0.49, 0.94, 0.09, 1.11, 0.51 (to 2021: 0.09, 0.58, 0.82, 1.82, 1.73) | not measured | the smallest fifth earns nothing in either period: that part holds | leave out the smallest, not keep the largest | `map.py` |

## Is a good cell good again the year after? (289 to 359 cells: source, move for cost, expected size, side)
| | Good cells | Their net that year | The year after | All cells the year after | Same choice on dealt days |
|---|---|---|---|---|---|
| 2022 to 2023 | 5 | +103 bps | -19 | -3 | -33 |
| 2023 to 2024 | 11 | +77 | **+64** | -1 | +11 |
| 2024 to 2025 | 27 | +82 | **+14** | -3 | -8 |
| 2025 to 2026 | 12 | +70 | -18 | -10 | -13 |

6 cells of 289 are above 0 in all 5 years, 0.5 on dealt days; 5 of the 6 are the situation of line 2. (The sixth: the bot's hourly sales when little move is expected.) Cells overlap: these 5 are not 5 proofs.

## The two factors (rule 21), on an account that shares its money (a fifth a bet at most; own costs)
| | Net a dollar traded, bps: 2022, 23, 24, 25, 26 | Traded a day, accounts | % a day, 5 years | Worst fall | Without its 10 best days |
|---|---|---|---|---|---|
| the state after a fall, no signal | -20, 51, 20, -23, -4 | 0.6 | 0.01 ± 0.08 | 79 % | -0.06 |
| learning, everything | -13, -4, 4, -3, -6 | 6.3 | -0.27 ± 0.09 | 99.7 % | -0.38 |
| learning, in the state | -2, 10, 9, 5, 3 | 2.6 | 0.15 ± 0.07 | 47 % | 0.04 |
| learning, purchases in the state | -3, 16, 14, 8, -3 | 1.4 | 0.13 ± 0.05 | 49 % | 0.05 |

- **What separates a fast idea that lives from one that dies is here: the same model loses everything (6.3 accounts a day at -4 bps) and earns (2.6 a day at +6) once it trades only in the state.** Fewer dollars, better chosen. But the state was named after these years were
  seen. (Learning's published line, 1/25 a coin at 9.5 bps, is another account: more spread out, so not to be compared.)
- One hour late: 0.07 and 0.09 % a day instead of 0.15 and 0.13.
- Room: in 2025 and 2026 its middle order is 1 % of the coin's hour on Kraken Futures for an account of 11,000 to 17,000 USD.
- 0.01 % left on a trade and 100 trades a day would be 1 % a day only if each trade used the whole account. With the money shared, 100 trades a day of a fifth are 20 accounts: of the four things watched here, the one that trades 6 accounts a day loses, those that earn trade 0.6 to 2.6.

## The trap I fell in, and what it taught
Counted by coin-hour, buying after a fall gave +90, +94, +110, +65, -25 bps; the account made -7, +68, +33, -13, +5. An hour with 20 coins counts 20 times in the first, once in the second. The difference WAS the fact: the gain is in the shared falls.

## Every shared fall, one vote each (`shared.py`, `votes.py`, `still.py`; the list: `LIST.md`, `tables/shared.csv`)
96 falls, 2018-09 to 2026-08 (18, 16, 15 in 2019 to 2021; 5, 8, 17, 14, 3 in 2022 to 2026-08). 25 coins most traded at the time, dead ones in. Start = first hour with over 2 in 3 of them fallen over 24 hours while a large move is expected, after 48 hours
without. Not covered: 2016 to 2018-08 (the forecast needs a year of hours).
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **After a shared fall the market comes back, by half of what I first said** | next 24 h, from the first hour: +125 ± 60 bps, 59 up of 100 (any hour of those years +7); 72 h +166 ± 96 | 2018-09 to 2021 +90 ± 81 (any hour +34); from 2022 +163 ± 89 (-11). By year from 2019: -2, -36, +334, **-315**, +295, +248, +238, **-234** | guess: forced sales end | 2 errors only; not in 2022 nor 2026, the hard years | weight, not a rule | `shared.py` |
| It can be had on Kraken | from 2022-04, mark one minute later, 46 falls: 4 h +62, 24 h **+162 ± 89, +141 after cost**, 72 h +251 ± 122 (+230). Waiting that minute costs 17 bps | our 25 | measured | 0.057 account traded a day x 70 bps net a dollar = **0.04 % of the account a day** | small, rare, beside another book | `still.py` |
| **A bounce does not say the fall is over** | 2021-05-16: +3 % in 24 h, -26 in 72 h; 2022-05-10: +3 then -37; 2020-03-09: 0 then -34 in 5 days; 2020-09-02 and 2022-11-08 fell at once | the list | - | - | hold no more than a day without a limit to the loss | `LIST.md` |
| **The end of a shared fall cannot be told from its middle, by what was tried** | still shared 6, 12, 24, 48 h after the start: next 24 h +122 ± 79, +79 ± 87, -13 ± 157, +138 ± 208; bought blindly at those hours +140, +100, +105, +95 (± 61 to 77). A pause (up over 4 h): +50 against +136 at the start to 2021, +171 against +198 since | 96 falls | - | - | no use in waiting | `still.py`, `shared.py` |
| Nothing known at the start tells the falls that go on | 12 things x 24 and 72 h: 1 gap at 2 errors; luck 1.1 (3 at most in 95 of 100). Open contracts closed (47 falls): gap -37 ± 181, -358 ± 291 | 96 falls | - | too few falls to see less than about 250 bps | - | `shared.py` |
| A lead: the falls made half or more in their last 4 hours come back more | +299 ± 117 bps in 24 h; +305 to 2021, +290 from 2022 | the only one of 24, as luck would give | guess: a rush ends sooner than a slide | to be counted on falls to come | the first thing to look at in each new fall | `shared.py` |
| **How a count misleads** | the same falls, next 24 h: every hour +224 ± 25; one vote a fall, all its hours +287 ± 52; **bought at its first hour +159 ± 103**. 2026: +251 by the hour (46 hours of 5 falls, 23 of them on 6 February and 5 June), -46 at the first hour | our 25, 2022-26 | the hours inside a fall are not known to be inside until it is over | - | **one vote an event, at the hour it can be known** | `votes.py` |

## What changed in 2026 for the largest expected moves? Nothing that can be shown (`change.py`; 25 coins of the time, 2019 to 2026-08)
| Asked | 2019 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|
| Of the really largest fifth of 4-hour moves, how many the forecast holds, of 100 | 41 | 51 | 56 | 29 | 42 | 50 | 34 | 40 |
| (coin-hours it marks, of 100: what chance would hold) | 21 | 25 | 30 | 12 | 19 | 27 | 15 | 17 |
| Next 4 h move there / elsewhere, % | 2.2 / 1.1 | 2.7 / 1.2 | 3.5 / 1.7 | 3.5 / 1.4 | 2.4 / 1.0 | 2.6 / 1.3 | 2.8 / 1.3 | 2.6 / 1.0 |
| Likeness of the coins there | 0.76 | 0.81 | 0.75 | 0.82 | 0.74 | 0.79 | 0.84 | 0.79 |
| Market's last 24 h against its next 24 h, there | -0.18 | -0.13 | -0.18 | -0.06 | -0.15 | -0.15 | -0.33 | -0.01 ± 0.17 |
| the same, elsewhere | -0.05 | 0.00 | -0.06 | -0.01 | 0.00 | +0.11 | +0.03 | +0.05 |

| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **2026 is not out of the ordinary** | after a shared fall (1 coin in 3 or more, one vote each): -5 bps, and 46 of 100 earlier windows of 8 months were as low; the bot's hourly trades of the largest fifth: -21 bps, 15 of 100 were as low | 81 and 41 windows, which overlap | 8 months hold few falls | "not shown" is not "unchanged": only a large change could be seen | do not explain 2026, count it | `change.py` |
| **When large moves are expected, the market's last day is partly undone; elsewhere it is not** | link of its last 24 h with its next 24 h: below 0 in 8 years of 8 (-0.01 to -0.33, one year's error 0.05 to 0.17); at 4 h also 8 of 8 (-0.04 to -0.11). Elsewhere around 0 at both | 2019 to 2026, 25 coins of the time; rises and falls together | guess: moves forced by borrowed money | a link of -0.15 explains 2 % of the next day; a year's average, known afterwards, is taken out, which pushes links a little below 0 | the general fact of which the shared fall is one case; for the bot: fade, or do not follow, a day's move in agitation | `change.py` |

## The next questions it opens
Closed by the section above: 1. can the end be told from the middle (no, by what was tried); 2. does it hold before 2022 (weakly). Still open:
(3. what 2026 changed: nothing that can be shown, above.) 4. is learning's own part the hour it picks, or the coin; 5. the speed of the fall (last 4 hours), on falls to come: about one a month, so a year for 12 cases.
