# Dig 16, `lasting`: taught from the price 5 minutes later, what does the model still read?
2026-12-24, 23:00 Paris. Rules, mark and expected outcome committed before any figure (`lasting.py`). 3 variants. **From 2022 on nothing here is blind: these years were read with this model before.**

## The answer
**The mark fails, and the idea behind the dig is wrong to 2021.** The model did not learn first what vanishes in a minute: the signals of the last one or two hours weighed 3 to 6 of 100 in it, whichever price it was taught from. What it reads is the market's last day (bitcoin and all coins together) and the hour of the week: 55 of 100 in 2018-21 on average, 72 from 2022.
- To 2021 teaching from the 5th minute changes nothing: 2.78 against 2.96 at 4 hours, 0.99 against 1.22 at 12, -0.30 against -0.14 at 24 (differences of 0.8 to 1.2 errors, all three on the wrong side).
- Looking further ahead leaves less, not more: only the 4-hour variant passed to 2021, so only it was read after.
- From 2022, at each coin's own cost: 0.29 on Binance, 0.64 on Kraken's mark. Beside the bot it takes away: 1.77 -> 1.57 and 1.74 -> 1.67, where +0.20 was asked. 2025-26 together are above 0 (0.41 and 0.39), carried by 2025; 2026 is under.

## To 2021, all filled at the 5th minute, 9.5 bps a side (`tables/past.md`)
| Taught from | hours ahead | Sharpe (t) | one hour late | net bps a dollar traded | dollars traded a day, of the account | 2018, 19, 20, 21 | each coin's cost of 2022 |
|---|---|---|---|---|---|---|---|
| **5th minute** | 4 | 2.78 (5.4) | 2.37 | 11.2 | 4.24 | 2.88 3.70 2.08 2.87 | 1.74 |
| **5th minute** | 12 | 0.99 (1.9) | 1.24 | 4.0 | 4.70 | 1.75 0.61 -0.04 1.64 | -0.12 |
| **5th minute** | 24 | -0.30 (-0.6) | -0.55 | -1.1 | 5.70 | 0.25 -0.69 -1.19 0.49 | -1.65 |
| the close (reference) | 4 | 2.96 (5.7) | 2.35 | 11.5 | 4.33 | 1.96 4.19 2.49 3.34 | 1.89 |
| the close (reference) | 12 | 1.22 (2.4) | 1.27 | 4.6 | 4.97 | 1.53 1.25 0.13 1.91 | 0.06 |
| the close (reference) | 24 | -0.14 (-0.3) | -0.20 | -0.5 | 5.73 | 0.51 -0.90 -0.86 0.68 | -1.48 |

- **Less turned over?** 2 to 5 of 100 less than the same model taught from the close. Looking further ahead turns over MORE, not less (4.2, 4.7, 5.7): the expected gain of a longer move passes the 19 bps more often. I had expected a third to a half less: wrong.
- **What is left larger?** No. Link of what is said with the move of the next 4 hours from the 5th minute: 0.087 against 0.085; on the tenth it expects most of: 48 bps against 49.
- **Coins of the time, dead ones in** (`tables/time.md`): 3.71 (t 7.2) against 3.82 for the reference; one hour late 2.57 against 2.11.

## From 2022-01 to 2026-08, each coin's own cost, NOT BLIND (`tables/later.md`)
| | Sharpe (t) | one hour late | net bps a dollar; before costs | dollars a day | 2022, 23, 24, 25, 26 | 2025-26 | beside the bot, bot alone -> with it | at 9.5 bps |
|---|---|---|---|---|---|---|---|---|
| **5th minute, 4 h**, Binance's 5th minute | 0.29 (0.6) | -0.11 | 1.8; 15.0 | 1.84 | -2.36 0.45 3.25 0.83 -0.68 | 0.41 | 1.77 -> 1.57 | 0.87 |
| **the same**, Kraken's mark 5 minutes after (from 2022-03) | 0.64 (1.3) | 0.22 | 4.2; 16.2 | 1.63 | -1.39 0.38 3.30 0.79 -0.63 | 0.39 | 1.74 -> 1.67 | 1.01 |
| the close, 4 h (reference), Binance's 5th minute | -0.06 (-0.1) | -0.56 | -0.3; 12.7 | 2.11 | -2.79 0.21 2.95 0.06 -0.77 | -0.15 | 1.77 -> 1.45 | 0.57 |
| the same, Kraken's mark | 0.25 (0.5) | -0.18 | 1.4; 13.3 | 1.89 | -1.92 0.23 3.00 -0.04 -0.70 | -0.21 | 1.74 -> 1.54 | 0.66 |

**Two factors:** Kraken's mark: 4.2 bps a dollar x 1.63 dollars a day of the account = 0.07 % a day, before any size; it lives in 2024.
**From 2022 the new teaching does better than the old, every year:** +0.35 and +0.39 of Sharpe, 13 of 100 less traded. The difference is 1.7 and 2.0 errors, 60 of 100 of it in 2025, on years already read, and it had the other sign to 2021. A lead at most: if this model is ever taught again, teach it from the 5th minute; it does not make it pay.

## Which signals carry it (shares of 100, the way's model, 4 hours, taught from the 5th minute)
| | 2018 | 2019 | 2020 | 2021 | 2022 | 2024 | 2026 |
|---|---|---|---|---|---|---|---|
| the market (bitcoin, all coins) | 20 | 31 | 31 | 38 | 42 | 43 | 45 |
| the calendar (hour, day of the week) | 20 | 23 | 28 | 30 | 30 | 29 | 27 |
| the coin's last 4 to 24 hours | 28 | 18 | 16 | 11 | 9 | 8 | 8 |
| its last 3 to 30 days | 21 | 22 | 18 | 17 | 16 | 16 | 17 |
| its last 1 to 2 hours | 5 | 3 | 3 | 2 | 1 | 1 | 1 |
| against the other coins | 5 | 3 | 3 | 3 | 2 | 2 | 2 |

So it is mostly ONE bet on all coins at once, paid at the cost of the small ones. Not tried, only noted: the same sayings traded on the cheapest coins only.

## Expected, and what happened
| Expected (written before) | Happened |
|---|---|
| 4 hours a little better than 2.96 at this fill | no: 2.78 |
| 12 hours 1.5 to 2.5; 24 hours under 1, failing | 0.99 and -0.30: both fail, worse than I said |
| money turned over a third to a half lower at 12 hours | wrong: higher |
| the last hour's signals lose weight | right in sense (4 to 3), but they never had much |
| from 2022: 0.3 to 0.8 alone; 2025-26 around 0 or under | 0.29 and 0.64; 2025-26 at 0.4: better than I said |
| beside the bot +0.05 to +0.15, mark failed | failed, and lower than I said: -0.20 and -0.07 |

## Proofs and limits
- Taught from the close, the code gives the candidate's sayings back with a difference of 0, and its published 2.96 (5.7) at the 5th minute.
- Hours without a trade in the 5th minute (5.5 of 100 to 2021, mostly 2017-18) teach nothing, and the position waits.
- Costs by coin are of 2022 to 2026 only; to 2021 the 9.5 bps are a convention.
- The coins of the time were not read from 2022 (the variant had failed). One seed; not rebuilt by a checker.
- Looked at: 3 variants, 3 references, 2 prices; 6 lines to 2021, 4 after, 2 on the coins of the time.

## Facts
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| L1 | Teaching from the price 5 minutes later does not find more that lasts | Sharpe less the reference's: -0.18, -0.23, -0.16 at 4, 12, 24 h (0.8 to 1.2 errors) to 2021; +0.35, +0.39 at 4 h from 2022 (1.7, 2.0; not blind) | 2018-04 to 2026-08, 25 coins; coins of the time to 2021: -0.11 | measured: the signals of the last hours weigh 3 to 6 of 100 only | signs opposed before and after 2022 | do not look for the first minute's loss in what is taught | `learning/lasting/tables/` |
| L2 | The learning model reads the market and the clock, not the coin | market + calendar 40 of 100 in 2018, 68 in 2021, 72 in 2026 | same | measured (shares of gain in the trees) | a share is not a gain | it is one bet on all coins: compare it to other market bets | same |
| L3 | Further ahead is less, and turns over more | 2.78, 0.99, -0.30; 4.2, 4.7, 5.7 dollars a day | 2018-21 | measured: the threshold of 19 bps is passed more often by a longer move | with this trading rule | 4 hours stays this model's length | same |
| L4 | At each coin's own cost, filled 5 minutes late, the model takes away from the bot | 1.77 -> 1.57, 1.74 -> 1.67 | 2022-01 to 2026-08, not blind | measured: 15 to 16 bps before costs, 12 to 13 of costs and funding | 2024 alone gains (3.0 -> 3.5) | closes this model as a strategy beside the bot | same |
