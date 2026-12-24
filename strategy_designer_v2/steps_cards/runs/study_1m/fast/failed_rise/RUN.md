# Dig 10, `failed_rise`: what does a coin market that falls alone reward? (2026-12-24)
Observed, 2018-01 to 2026-08; proves nothing alone. The 50 pairs most traded at the time (8 in 2018, 28 in 2019), dead ones in, stocks and metals out; daily closes; one vote a day of signal. Questions and guesses committed before each look (`look.py`, `shorts.py`, `why.py`).

**In short**
1. **A rise that fails says nothing.** Neither the coin nor the market does anything special after it: nearly the same as A34, the year decides.
2. **What turns with the year is the rise that HOLDS.** In the good years such a coin goes on beating the others; in 2022, 2025 and 2026 it falls behind them.
3. **The bot's shorts do not earn little in the hard years: they earn as much a dollar as its longs, and half of its gain.** What went is the longs' gain, and a short has less to win than a long had.

## 1. After a new 20-day high (look.md; bps in 5 days, errors from 0)
FAILED: closes back under the old high within 3 days (2,039 cases, 880 days). HELD: does not (2,367 cases, 920 days).
| | 2022 | 2025 | 2026 | 2023 | 2024 | 2018-21 by year | hard three | six others |
|---|---|---|---|---|---|---|---|---|
| ordinary day | -179 | -91 | -67 | +105 | +105 | -180, +25, +204, +333 | | |
| FAILED: whole move | -302 | -176 | +106 | +75 | +145 | +156, -44, +469, +138 | -126 (1.4) | +176 (2.3) |
| FAILED: the coin's own | +32 | +43 | +224 | -84 | +101 | +18, +13, +38, -136 | +98 (1.7) | -14 (0.4) |
| HELD: whole move | -337 | -246 | -406 | +124 | +150 | -90, +190, +503, +473 | -332 (3.0) | +300 (3.6) |
| **HELD: the coin's own** | **-85** | **-67** | **-294** | -24 | +68 | +233, +179, +179, +75 | **-150 (2.2)** | **+97 (2.6)** |
- Failed, year's average out: +14 bps at 5 days (0.2), +41 at 10 (0.4). By the mark fixed before, no fact of its own; and not quite "the same as A34" either: the years follow their own average at 0.59 (5 days) and 0.82 (10 days), 0.6 was asked at both.
- Guess before: the failed coin would lag by 20 to 60 bps. Wrong: 0.
- The market itself: 40 failures of the average coin, 51 of bitcoin in 9 years: less the year -223 (1.1 errors) and -191 (1.6) in 10 days. Too few to tell.
- 180 cells, 28 beyond 2 errors; 200 random slides give 10, 19 in 95 of 100, 25 at most: there is something, and most of it is in HELD.

## 2. Why does a rise that held turn? (why.json; a look that starts from what was seen: it can explain, not prove)
- **It is the new high, not strength.** The coin of the same day with nearly the same 20-day gain and no new high does nothing: +20 (0.3) and +1 (0.0). Strength over 20 days says nothing of the next 5 in either kind of year (links -0.006 and -0.028).
- **In the good years it is the large coins' highs that go on:** the 25 most traded +195 (3.9), places 26 to 50 -44 (0.7). In the hard years both fall behind, -115 and -141.
- **Nothing known that day explains it** (six things, mark: 2 errors in both kinds of year). The nearest, as guessed: the average coin under its 200-day mean. In the hard years -197 (2.6; 204 days) under it, +83 (0.8; 41) over it; in the other years no difference (+132, +82). So it does not tell the hard years beforehand.
- Not a few cases: without the 10 heaviest days -145 (2.5) and +42 (1.2): the hard side stands, the good side leans on few days. One day later: -106 (1.4), +52 (1.3): it fades.
- **Guess at why:** in a good year new money meets a new high; in a hard one the high is where holders sell.
- **Two factors**, sold against the average coin in the hard years: 150 bps before costs, 112 after four trades (error 68), about 92 days a year. With 1 % of the account on each side: 0.003 % of the account a day; with 10 %, 0.03 %. And the kind of year must be known, which nobody can.

## 3. The bot's shorts (shorts.md)
Bps a dollar held a day. "No choice" = the same coins sold on the year's average day.
| | 2018 (4 months) | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| sold, % of its dollars | 50 | 34 | 21 | 26 | 37 | 33 | 27 | 33 | 41 |
| short: no choice | 50 | -8 | -45 | -54 | 26 | -24 | -24 | 7 | 5 |
| short: choice of days (error) | 108 (98) | 26 (24) | 58 (14) | 69 (29) | 16 (26) | 24 (12) | 22 (29) | 7 (19) | 9 (17) |
| **short: net, costs and funding in** | 151 | 12 | 12 | 13 | **35** | -7 | -7 | **6** | **6** |
| **long: net** | -27 | 41 | 77 | 80 | **21** | 42 | 62 | **12** | **0** |
| account, bps a day: shorts, longs | 0.97, -0.16 | 0.06, 0.41 | 0.02, 1.45 | 0.03, 1.25 | 0.51, 0.48 | -0.13, 1.60 | -0.13, 2.69 | 0.11, 0.49 | 0.26, -0.02 |
- **Neither guess holds as worded.** (1) "Shorts do not pay": true in five years of nine for a plain short, not in 2022, 2025, 2026. (2) "Written on rising years": it sells 33 to 41 % of its dollars in the hard years, and its choice of days on that side is above 0 in 9 years of 9 (+22 bps, 2.7 errors, all years).
- **The hard years together: shorts +13 bps net a dollar, longs +10.** Shorts look small because longs once made 40 to 80. A plain short of our coins had only 7 and 5 bps a day to give in 2025 and 2026; a plain long had 25 in 2023 and 2024, 43 to 52 in 2020 and 2021.
- **What shrank on both sides is the choice of days:** shorts +58, +69 (2020, 2021), then 16, 24, 22, 7, 9; longs about 45, then 23 and 8. Errors of 10 to 30 a year: the drop is seen on both, not proven on either.
- It adapts: the share sold in a quarter follows the coins' move of that quarter (link -0.61), hardly the 2 years before (+0.28). 34 of its 94 strategies sell, 17 of them for half their dollars or more, 7 never buy.
- The coins of the time fell more than ours: a plain short of them gave 18 and 9 bps in 2025 and 2026 (17 and 8 net of funding).
- Limits: "held" is the position at the close before, so trades inside a day are poorly seen; every strategy was confirmed on all these years: the level of the choice is flattered.

## The squeeze
Largest rise in 10 days among the coins of the time: Dogecoin x 7.8 (January 2021): a short of 1 % of the account loses 6.8 % of it. After a failed high: Dogecoin x 4.8 (April 2021), 3.8 %. After a high that held: Hedera x 3.5, 2.5 %. By closes; higher inside a day. Coins outside the 50 most traded did worse (F5: x 40).

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| A rise that fails says nothing of its own | own part in 5 days +21 bps (0.7), 10 days 0 (0.0); year out +14, +41 | 2018-26, 50 of the time, 880 days | measured | the market itself: 40 to 51 cases | do not sell a failed high | `failed_rise/look.md` |
| **A new 20-day high that holds 3 days beats the other coins in good years and trails them in hard ones** | own part, 5 days: +97 (2.6) in six years, -150 (2.2) in 2022, 2025, 2026; each hard year under 0 | 2018-26, 920 days | the high, not strength (its twin: 0); guess: holders sell there | found while looking for another thing; good side leans on 10 days; fades a day later | why trend followers starve in hard years | `failed_rise/why.json` |
| No state known that day tells which of the two it will be | 0 of 6 | same | - | under the 200-day mean -197 (2.6), in hard years only | - | `failed_rise/why.json` |
| **In hard years the bot's shorts earn as much as its longs** | net 13 against 10 bps a dollar a day; 0.51/0.48, 0.11/0.49, 0.26/-0.02 bps of the account a day | 2018-26, replay | measured: what went is the longs' gain | errors about 12 | corrects "its shorts earn little" | `failed_rise/shorts.md` |
| Its choice of days on shorts is above 0 in 9 years of 9, shrinking | +22 (2.7) over all; 16, 7, 9 in the hard years | same | - | flattered: confirmed on these years | - | `failed_rise/shorts.md` |

## Next question it opens
The choice of days shrank on BOTH sides, shorts and longs, from 2022 or 2025: that is the bot's own fading, seen without the market's direction. Is it the same strategies that lost it on both sides, or did days become harder to tell apart for any rule?
Not looked at: highs of 50 or 100 days; hours; what the open contracts do at a high that holds.
Scripts: look.py (test, read), shorts.py, why.py. Data outside git: /root/later (later/data.py, from 2017-08).
