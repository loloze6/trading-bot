# Study: how much can the bot really earn by the end of 2027? (started 2026-12-23)

Branch `study-1m-20261223`. Scripts and outputs: `runs/study_1m/`. No live file, no order, nothing merged. Days after 2026-08-31 choose and tune nothing.

## State (2026-12-23 21:45 Paris)
| Lead | State |
|---|---|
| The arithmetic | done, below |
| 1. Capacity | done on 15 samples of the books (finding 13); 19 taken in all, stopped 2026-12-24: the machine restarts when idle, and direction 18 measures the cost better |
| 2. One coin against another | failed on 35 coins, and by a little on the 50 most traded of every pair Binance ever listed (finding 9); read once on 2022 on: failed (finding 29) |
| 3. Outside information | nothing found in 14 variants |
| 4. What limits the return | maker orders, skipping small trades, sizing by swing, more coins: no gain; netting: our costs are over-counted |
| Daily strategies on another hour of the day | done: they hold at noon (finding 18) |
| Other markets (gold, oil, indices) | failed (finding 21) |
| Would more ideas pay | done: different ones, not more of the same (finding 24) |
| 5. When to add money | done: findings 17 and 23 |
| The honest figure on the prices the bot trades | done: +42 to +55 % a year from 2022, about +14 % from 2025 (finding 11) |

## The arithmetic
Goal: 1,000,000 USD won between now and 2027-12-31.
| Start | Money multiplied by |
|---|---|
| 538 USD | 1,860 |
| 10,000 USD | 101 |

**What we measure.** Test 3's +63.6 % a year (v28, 20 % worst fall) is read on years its strategies were found on. The replay without hindsight (`combine/portfolios/v28/honest.daily.csv.gz`: each 4 months traded by a portfolio built on the results before them; research coins), at one size giving a 20 % worst fall:
| Days | A year | Sharpe (± its error) |
|---|---|---|
| 2018-09 to 2026-08 | +67.6 % | 2.12 ± 0.35 |
| 2018-09 to 2021 | +127 % | 2.88 ± 0.55 |
| 2022 to 2026-08 | +35 % | 1.44 ± 0.46 |
| 2025 to 2026-08 | +9 % | 0.51 ± 0.78 |

It is not free of hindsight: its rules and its pool of ideas were written by people and models who had seen these years. It charges the engine's costs (about 16 bps; paid: 9.5) and no funding.

**What the goal asks.** The fastest a bet can grow is fixed by its Sharpe S: at best e^(S²/2) a year, with a yearly swing of S x 100 %.
| | Sharpe needed, at the size that grows fastest | What that size does |
|---|---|---|
| x 1,860 | 3.9, every day of the year | a swing of 390 % a year: falls of 90 % and more are normal |
| x 101 | 3.0 | a swing of 300 % a year: the same |

On the replay's own days from 2022, the size that grows fastest gave x 2.9 a year, with an 80 % worst fall; over all days x 11, with a 93 % fall. **No size reaches x 101.**
**Capital that would win 1,000,000 USD in a year,** if the market could take it (lead 1): 1.6 M at +64 %, 2.9 M at +35 %, 11 M at +9 %.

## Findings
**Correction (2026-12-23, 21:00 Paris).** My scripts charged funding about 8 times too low before 2025-12-10: the file on disk holds a rate per hour, one row every 8 hours, and I summed the rows. Fixed (`cross_section.py`, `read_rate`; equal to Binance's own file on 24 coins, 0 difference) and every script that charges funding rerun; the figures below are the corrected ones. No conclusion moved: finding 11 went from +57 to +55 % and from +44 to +42 % a year. The fault is only in this study's scripts; the engine reads the file as its note says.

All on the replay without hindsight unless said; 25 research coins, **spot prices** (test 3 found v28 falls deeper on the traded prices: these returns are too high until `joined_replay.py` ends), each line sized to a 20 % worst fall.

**1. The replay's pool hides little hindsight** (`pool_hindsight.py`). Its pool was confirmed on all years. The same simple rule played on every idea ever tried (2,006, failures included) gives Sharpe 1.29, on the kept pool 1.27 (error 0.39); per idea taken, 84 % of the kept pool's result. Above the 80 % written before: the replay stands. Not measured: the ideas were written in 2026 by a model that knows these years.

**2. Costs decide a large part of the return** (`capacity.py`):
| Cost of a trade | A year | From 2022 | From 2025 |
|---|---|---|---|
| the engine's (about 16 bps) | +67.6 % | +35.1 % | +8.8 % |
| paid by the live bot (9.5 bps), and funding | +88.1 % | +52.3 % | +20.0 % |

**3. The bot sends 82 % of the trades we charge** (`netting.py`): it sends one order a coin where our calculations, test 3 included, charge each strategy's own (v28 81.7 %, v8 82.8 %: the choice between them does not move).

**4. Capacity** (`capacity.py`; from 2022, a year):
| Account | One order at a time | In 6 parts, the book refilling between them (assumed) |
|---|---|---|
| 1,000 | +60 % | +60 % |
| 10,000 | +59 % | +60 % |
| 100,000 | +52 % | +58 % |
| 300,000 | +40 % | +55 % |
| 1,000,000 | +23 % | +48 % |
| 3,000,000 | +9 % | +33 % |
| 10,000,000 | -2 % | +16 % |

The account's size is not the limit up to about 100,000 USD.

**5. Maker orders (F12) cost more, not less** (`maker.py`, `maker_minutes.py`; Kraken Futures' own candles): paying at once 8.4 bps; resting 2, 5, 15 minutes then paying: 11.2, 12.6, 14.4; resting 1, 2, 4 hours: 16.8, 18.9, 19.7. After a decision the price goes on in the trade's direction (6 bps in the first hour, 25 in a day), so the orders not filled cost more than the fee saved. Speed is worth money; a resting order is not. **This covers signals that follow the move, as most of ours do; a strategy that waits for the price to come back was not tested** (direction 5 of the second wave).

**6. No gain:** leaving small trades out (`buffer.py`, Sharpe from 2022 1.58 to 1.60 against 1.59); sizing by the recent swing (`sizing_coins.py`, 1.59 and 1.68 against 1.74); more coins (12 coins 1.64, 18 coins 1.72, 25 coins 1.74).

**7. One coin against another, 35 coins** (`cross_section.py`, days to 2021): the best of 9 variants has t 0.94; asked 2.5. Not read from 2022. The test was weak: with 6 to 22 coins a true Sharpe of 1 gives t 2.2.

**8. Outside information** (`outside.py`): 14 variants on days to 2021; 1 passed (the US 2-year rate on the portfolio, t -3.3) and changed sign from 2022 (+0.5).

**9. One coin against another, the 50 most traded pairs of the day, dead coins included** (`cross_section_wide.py`, days to 2021, 15 bps a trade): **fails the bar written before (t 2.5), by a little.**
| Long the coins that rose most over | Sharpe | t |
|---|---|---|
| 7 days | 0.64 | 1.25 |
| 14 days | 1.07 | 2.09 |
| 28 days | 1.16 | 2.26 |
| 56 days | 0.70 | 1.37 |
| 112 days | 0.17 | 0.33 |

The four others (last days' fall bought back, 1 and 3 days; calm coins; rising volume): Sharpe -3.56 to 0.19. 28 days earned in each year 2018 to 2021 (+18 to +50 points), as did 14 days. It is the best of 18 tries, so luck is not excluded. The bar is not lowered after the result, and **2022 to 2026 was not read**: those years stay clean for one test of this idea, if the operator wants it. Funding is not charged; whether Kraken Futures lists these coins was not checked.

It would help if it is real (`momentum_adds.py`, days to 2021): correlation with the portfolio 0.00; a quarter of the risk in it takes the Sharpe from 2.55 to 2.84 (asked before: +0.2). Read there on its best years: the real gain is smaller.

**10. The bot is already fast enough.** The price goes on 6 bps in the hour after a decision, but the live bot's orders leave 16 to 28 seconds after the hour (`live_preparation/02_clock.md`, `06_live.md`): nothing to win there.

**11. The honest figure, on the prices the bot trades** (`joined_replay.py`: 76 strategies, 0 failed; `traded.py`, `traded_costs.py`). Replay without hindsight, 2022 to 2026-08, 25 research coins, funding, 9.5 bps a trade, one size giving a 20 % worst fall:
| | A year | Sharpe (± 0.46) | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|---|---|
| Every strategy's trade paid | +42 % | 1.60 | +45 | +49 | +110 | +18 | -5 |
| Only the trades the bot sends (82 %, finding 3) | +55 % | 1.77 | +57 | +65 | +140 | +25 | -1 |
| The same, on spot | +62 % | 1.89 | +69 | +67 | +129 | +27 | +25 |

Expected before: 33 to 38 %. It is better, and three things hold it down: **from 2025 it gives about +14 % a year** (Sharpe 0.5 to 0.7 ± 0.78); the size is chosen knowing the worst fall; the ideas were written by a model that knows these years.

**Checked by the independent checker (2026-12-24, `study_1m/fast/checker/CHECKS.md`): HOLDS on what was rebuilt.** Five of the most held daily strategies from raw prices: 12,324 coin-days held, none differs, none uses a later price; the weights use only past windows; the table comes back to the point. To say beside the figure:
| Each at its own 20 % worst fall | A year | Sharpe | From 2025 |
|---|---|---|---|
| as published | +55 % | 1.77 | +14 % |
| without its 10 best days of 1,690 (worst days kept) | +25 % | 1.24 | -4 % |
| without its 2 best coins (ZEC, ETH) | +36 % | 1.65 | +3.5 % |

November 2024 alone gave 40 of the 220 points won. Not checked: the 71 other strategies' signals (the sixteen 4-hour and hourly ones included); who may be held is not free of hindsight (step 5 reads all years). **On Kraken's mark price** (from 2022-03, daily strategies, positions unchanged): +40.4 % a year becomes +40.7 %, Sharpe 1.50 and 1.49: stale last trades do not explain the figure (the decisions themselves were still taken on last trades). The sixteen 4-hour and hourly strategies: being rerun.

**12. The cost of a trade is what the result hangs on** (traded prices, trades sent):
| Cost | 4 bps | 6 | 8 | **9.5 (paid)** | 12 | 16 (the engine) |
|---|---|---|---|---|---|---|
| A year | +76 % | +68 % | +61 % | **+55 %** | +40 % | +21 % |

**13. Capacity on the traded prices** (15 book samples, small orders raised to the 9.5 bps paid; a year, from 2022):
| Account | One order | In 6 parts (the book refilling: assumed) |
|---|---|---|
| 1,000 to 10,000 | +55 % | +55 % |
| 100,000 | +47 % | +54 % |
| 300,000 | +35 % | +53 % |
| 1,000,000 | +20 % | +42 % |
| 3,000,000 | +9 % | +28 % |

**14. The hourly strategies were chosen without 9 of the coins they trade.** Their records hold no day of ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE and part of XRP (from 2022: about 40 % of their coin-days): Kraken spot's hours for them were completed on 2026-12-22 and 23, after the records were made. v8 (3 hourly strategies) and v28 (8) trade most of these coins. It is no loss at the paid cost: those coins gave them Sharpe 0.82, the recorded ones 0.95. Trading only the recorded coins (`record_coins.py`) gives 1.71 against 1.77: not proposed. To do by the operator's go: remake these records, so the next version is chosen on them.

**15. Hourly strategies pay on the traded prices at the paid cost** (alone: Sharpe 0.95, spot 0.92), not at the engine's. In 2026 they lost (-18 %).

**16. The research's cost turns few ideas away** (`paid_choice.py count`): at the paid cost, 9 of the 165 confirmed ideas turned away as not paying would enter; 84 ideas have no chart file and were not read.

**17. When to add money, first reading** (`adding_money.py`, 20,000 years drawn from finding 11's days, trades sent):
| If the edge is | 1 year in 10 below | The middle year | 1 in 10 above | Years lost | A fall over 20 % |
|---|---|---|---|---|---|
| as measured | +9 % | +53 % | +127 % | 5 % | 16 % |
| half of it | -14 % | +20 % | +79 % | 24 % | 50 % |
| none | -32 % | -5 % | +41 % | 57 % | 81 % |

Three months of results tell almost nothing: a bot with no edge passes the test 42 times in 100 (a true edge 79). After 6 months 28, after 12 months 10.

**18. The daily strategies do not hang on midnight** (`noon.py`; 60 strategies, 0 failed; joined prices, 2022 to 2026-08; the noon book is a new one, never chosen on):
| The daily strategies, on days closing at | Sharpe | A year at a 20 % fall | Sharpe from 2025 |
|---|---|---|---|
| midnight (today) | 1.47 | +37.3 % | 0.72 |
| noon | 1.24 | +23.3 % | 0.27 |
| half the money on each | 1.52 | +38.3 % | 0.57 |

Asked before: noon at least 60 % of midnight; it gives 84 %. This is the best sign so far that the edge is real. Half on each clock does not pay (asked +0.1): **not proposed**.

**19. Choosing the strategies at the paid cost changes nothing** (`paid_choice.py replay`): Sharpe 2.31 against 2.29 over 2018-09 to 2026-08, 1.76 against 1.77 from 2022; 92 % of the strategies are the same. Not proposed.

**20. Lending the idle money to the longs (holding the coin, selling its perpetual) is not worth it:** on BTC the funding paid 5.2 % a year in 2025 and 1.8 % in 2026, ETH 5.0 and 2.8, before the fees of two markets. Dropped, no test run.

**21. Other markets** (`other_markets.py`): Kraken Futures lists gold, silver, copper, oil, gas, the S&P 500 and the Nasdaq 100. Following the trend on these 8, the published rule: Sharpe 0.46 from 2008 to 2021, **-0.05 from 2022**; beside the bot 2.50 to 2.57, then 1.62 to 1.51. Fails its bar. Holding them all: 0.22 then 0.89, +0.05 then +0.13 beside the bot, less after funding: fails too (+0.1 asked in both). Their volumes are thin (20,000 to 6 million USD a day).

**22. Kraken's fee does not fall at our size:** 5 bps up to 5 million USD traded in 30 days, 4.5 above (public fee schedule, 2026-12-23): an account of about 350,000 USD at this size. Before that no saving.

**23. When to add money: the conditions, written before the results.** The money added is money that can fall by 40 % (half the edge and a bad year). For 10,000 USD planned (`adding_money.py`), won in a year, USD:
| | Edge as measured: a bad year (1 in 10) / middle | Half of it | No edge |
|---|---|---|---|
| All on day 1 | +945 / +5,254 | -1,371 / +2,029 | -3,198 / -515 |
| 1,000 first, the rest after 3 months if passed | +80 / +2,842 | -628 / +319 | -1,764 / -146 |
| 1,000 first, the rest after 6 months if passed | -5 / +1,801 | -396 / +181 | -734 / -129 |

| Step | All of these |
|---|---|
| **From 538 USD to a first real amount** (the machine is proven; the edge is not) | 30 nights in a row whose replay is identical; 300 trades or more at 12 bps or less on average; no hour missed that is not explained. The amount: one whose 40 % the operator accepts losing |
| **To the full amount** | 6 months since the start; at least +5 % won; never more than 20 % under its highest; costs still at 12 bps or less |
| **Above 100,000 USD** | orders sent in parts, first proven at a smaller size (finding 13) |
| **Back one step** | a fall over 20 % from the highest (1 year in 6 with a true edge, 5 in 6 without); or costs over 12 bps on 300 trades |
| **The line of the result, % won since the start** | month 3: -1; month 6: +5; month 9: +13; month 12: +22 |

A change of version starts the count again for the edge, not for the machine.

**24. What more research brings** (`more_ideas.py`; the replay's rule on a part of the 229 ideas; spot, paid costs, from 2018-09):
| Pool | Ideas | Sharpe | From 2022 | From 2025 (± 0.78) |
|---|---|---|---|---|
| a random quarter of the families (middle of 6 draws) | 59 | 1.45 | 1.27 | 0.97 |
| a random half (6 draws) | 112 | 1.79 | 1.39 | 0.92 |
| found by 2026-11-25 | 140 | 2.13 | 1.91 | 0.58 |
| found by 2026-11-30 | 171 | 2.24 | 1.86 | 0.54 |
| found by 2026-12-10 | 200 | 2.19 | 1.80 | 0.63 |
| all (2026-12-19) | 229 | 2.38 | 1.89 | 1.05 |

Asked before: over +0.2 for the last doubling. The random halves say yes (+0.59); by date, the 38 families found since 11-30 brought +0.14 (1 draw in 10: under +0.04, over +0.36), and +0.03 from 2022. The number of different bets made the portfolio; the research as it ran in December mostly repeats them (NEXT_STEPS A31: 5 of a night's 6 paying ideas repeat a held bet). The dates were tried after reading the halves. More of the same is not the lever; a bet of another kind is.

**25. The coin-against-coin book, completed without reading 2022 on** (`momentum_case.py`): funding does not hurt it (2020 and 2021: Sharpe 1.39 with, 1.35 without; 72 % of the money has its own rate). But Kraken Futures lists **30 of the 50** coins most traded on Binance in August 2026, under the 35 asked before: this exact book cannot be traded; a smaller one on Kraken's own coins must be written and tested. Spread there: 4.6 bps in the middle. So: first one test that says if the effect is real (2022 to 2026-08, rule already written in `cross_section_wide.py check mom28`: Sharpe over 0.5; a true Sharpe of 0.8 passes 3 times in 4, no effect 1 time in 7), then, only if it passes, the version Kraken can trade. **Waits for the operator: it uses these years once.**

**26. Aiming at 2 % a day** (the operator's question; `per_day.py`; 2022 to 2026-08, 25 coins, traded prices). An average coin moves 3.3 % a day, BTC 1.8 %.
| | 2022 to 2026-08 | From 2025 |
|---|---|---|
| The bot earns on an average day | +0.13 % | +0.045 % |
| Its usual daily swing | 1.4 % | 1.3 % |
| Days up, of 100 | 51 | 51 |
| Days at +2 % or more / -2 % or less, of 100 | 5.3 / 3.0 | 4.1 / 4.5 |

In position, the 60 daily strategies capture **8 %** of the coins' moves (100 % = always right): right on 50 coin-days of 100, on somewhat larger moves; counted by the size of the moves, right 54 times in 100. The best three of 28 (picked after the fact): 21, 23 and 38 %.

To grow 2 % a day with one up-or-down bet a day, in and out at 9.5 bps:
| Bet | Right, of 100 days | Middle worst fall in the year |
|---|---|---|
| one average coin, all the money | 85 | 19 % |
| the same, borrowed x2 | 72 | 55 % |
| the same, borrowed x3 | 69 | 79 % |
| BTC, all the money | impossible even always right | - |
| BTC x3 | 76 | 44 % |
| only to pay the costs (average coin, x1) | 55 | - |

In Sharpe: 9.6 with a middle worst fall of 20 %, 5.7 with 40 %, 4.4 with 60 %; the bot has 1.77. At any size it grows at most about 0.4 % a day, with falls of 60 to 80 %.

**27. Deciding several times a day** (`faster.py`). Our strategies, earned per dollar traded before costs, traded prices from 2022: daily 37.8 bps, 4-hour 21.3, **hourly 15.6**; the cost is 9.5. The hourly ones are a different bet (correlation with the daily ones -0.02) and lift the whole book's Sharpe from 1.51 to 1.77; in 2026 they earn -4.3 bps before costs.
Nine simple hourly rules (past move of 1, 4, 24 hours, held 1, 4, 24), days 2017 to 2021, the way read on the same days (18 tries): **none passes** (asked t 2.5 after costs; the best 0.46). The best: a coin's last hour partly reverses, 10 bps a dollar traded against 9.5 paid (Sharpe 3.8 before costs, 0.2 after), and 4.6 if one acts an hour late. Not read from 2022. The bets exist; the cost takes them.

**28. The main figures reproduce** (2026-12-23): `traded.py` from an empty cache and `traded_costs.py 15` give byte-identical files.

**29. The coin-against-coin book fails on 2022 to 2026-08** (`mom28_final.py`; read once, rule and pass mark committed before, commit d7b8d2200ab; decided by the design session on the operator's autonomy for the night). Asked: Sharpe over 0.5 after costs and funding. **It gives -0.16** (t -0.34), worst fall 41 %; one day late -0.27; 2022 -38 %, 2023 +19, 2024 0, 2025 +22, 2026 -19. Beside the bot: 1.62 becomes 1.56. On only the coins Kraken lists today, which flatters it: 0.27. Its 1.16 to 2021 was the best of 18 tries, and luck is the likely reason. Closed: this rule; not looked at: other horizons (hours), or coins against others inside a model (direction 2).

**30. One strategy that trades live hangs on midnight, and has earned nothing since 2023: 074-01.b1.d2, "first up day in a fall, sold"** (daily, only sells short; weight 0.2 in v8, 7 to 9 % of the replay's weights, held 13 windows of 14). Direction 1, to 2021, on the bot's own engine: Sharpe 0.90 on days closing at midnight, 0.45 at 6 h, 0.02 at 12 h, 0.26 at 18 h (error about 0.4 each). The independent years (`one_live.py`, `noon/`, 2022 to 2026-08, traded prices, paid costs): **-0.10 at midnight, 0.08 at noon**; 2022 +0.86 (the falling year), 2023 -1.09, 2024 -0.17, 2025 -0.65, 2026 -0.92. In the book it is worth nothing either way: Sharpe 1.77 with it, 1.79 without, and it does not protect on the rest's 20 worst days (+0.16 of its usual day). Not a fault and not urgent; not removed by hand (a portfolio is built by step 10's rules). To do by the operator's go: a rule for ALL daily strategies, "it must also earn at another closing hour", tested as a rule of admission. The other daily strategies held long enough do as well at noon as at midnight (23 strategies, middle Sharpe 0.67 and 0.64). **Completed 04:05 Paris:** strategy by strategy from 2022, 4 of the 44 daily ones with 26 weeks or more lean on midnight (2.2 expected by luck), midnight is better in 20 of 44: a coin toss; no kind stands out. 074-01.b1.d2 earns nothing at either hour with 7.8 % of the replay's weight: its midnight to 2021 looks like luck that did not last. To 2021 the five daily strategies held most after it do not hang on midnight: together 1.32 at 0 h, 1.46 at 6 h, 1.54 at 12 h, 1.38 at 18 h. None of the six held most hangs on it in both periods. **The admission rule on the closing hour is NOT proposed** (replayed 2018-09 to 2026-08, each strategy judged on earlier windows only): "earned at noon before" changes nothing (book 2.38 to 2.34), "at least half of midnight's Sharpe at noon" costs (2.12; -0.44 to -0.07), more than removing as many at random. 4 of 44 lean on midnight in both periods, 3 expected by luck. No past-only rule tried here removes 074-01.b1.d2.

31. **The bot's fall is a smaller gain per dollar traded, in every strategy** (direction 12, first table, `fast/fade/tables/by_strategy.md`; the 15 live strategies at the live weights, spot, 9.5 bps and funding; not the replay without hindsight). Before costs, a dollar traded gave 117 bps in 2018-21, 71 in 2022-24, 15 from 2025; the bot trades as much as before and costs stay at 3 points a year; all 15 bring less than in 2018-21, 9 of 15 are above 0. Not a steady slope: 2018 and 2022 were weak and it came back. **A correction to "chosen on the years to 2021":** these 15 were chosen on 2018 to 2025 together, so the choice of years alone cannot explain a fall inside 2018-2025. The Sharpe of 2025-26 on 20 months is known to about +/- 0.8. Causes: being measured.

32. **The bot's own delay costs it almost nothing** (direction 13, `fast/delay/RUN.md`; 92 strategies the replay held, one-minute prices of Binance, 2018-09 to 2024-12, before costs). In 2022-24 a dollar it trades gives 41.7 bps at once, and loses 0.4 when 1 minute late, 0.2 at 15 minutes, 2.2 at an hour, 2.0 at 4 hours. Hourly strategies keep 15 of 18 bps an hour late. Exception: the openings of the 4-hour strategies lose 4.2 bps in the first minute (t 8.3), a tenth of the dollars, about 0.15 % a year: not worth a change. On Kraken's mark the same: 41.5 bps, 0.4 lost after 1 minute, 0.4 after 5, 2.6 after 60. Of the night's 182 shared ideas (to 2021), 68 have t 2 at once and 51 of these could be held by an hourly bot: what follows a move keeps its gain for hours, bets on a return lose half in 25 to 60 minutes. Speed is not what holds the bot back. Spreading an order costs 0.2 bps over 15 minutes, 0.8 over 30, 1.6 over 60 (t under 2, mark, 2022-03 to 2024): the six parts of finding 13 cost under 1 bps; how fast the book refills between parts is not measured. Direction 13 closed. Waiting never pays. So delay is not why the bot fades, and large orders can be spread. (In contrast the night's fast ideas lost half their gain one bar late.) Positions from 2022 are those decided on spot prices.

33. **Why the bot fell from 24.9 points a year (2018-21) to 1.6 (from 2025)** (direction 12, `fast/fade/RUN.md`; same 15 strategies, spot, size 1):
| Cause | Points a year | How sure |
|---|---|---|
| The coins rose less, and the bot earns only in months when they rise | -11.2 (48 %) | fairly: a line fitted to 2021 said 18.3 for 2022-24, 19.1 came |
| Coins listed after 2018-05 stopped paying, beyond their market | -4.7 (20 %) | 90 draws of 100 |
| The old coins pay less, beyond their market | -4.2 (18 %) | not sure |
| More of the money on the later coins (71 %) | -2.8 (12 %) | arithmetic |
| Costs, funding, number of trades | about 0 | sure |

    - **The 15 strategies are largely one bet: coins rise.** Net points 2016 to 2026: 22, 48, 9, 16, 40, 36, 4, 25, 29, 1, 3; the weak years are the years coins fell. From 2025 it did about 9 points a year worse than its market line, but so it did in 2018 (-4) and 2022 (-8): in weak years even the rising months pay little. **About three quarters of the fall is the kind of year; what is left (3 points, +/- 6) is inside the error.** Rising signals came as often and failed: 10 days after a rise began the coins had lost 3.9 % (2025), 2.4 % (2026), 3.4 % (2022).
    - **Luck?** If the true Sharpe had stayed 2.0, a stretch this poor comes about 1 time in 100; at 1.45, what the market leaves, 7 in 100. "It comes back" or "worn out" cannot be settled: by results alone it takes about 22 months. No early sign was found. Always-long and the plain 20-day trend faded as well.
    - **A record promises twice what the first unseen year gives:** ideas with t of 2 on their past, Sharpe 1.21, then 0.50; every idea without choice, 0.75, then 0.59 (748 ideas, 6 starting years; many cousins, all written knowing these years). So choosing on a good past did no better than not choosing. How to choose instead: direction 17, `fast/choose/`.
    - The 7 old coins alone earn from 2025 (Sharpe 1.37): choosing them now would be a choice made after the fact.

34. **Kraken Futures' prices are not behind enough to earn from, and its trade candles have a fault** (direction 11, `fast/lag/RUN.md`, 0 variants, 2022-03 to 2024-12). After Binance moves 40 to 80 bps in 5 minutes, what is left an hour later, entering a minute after, is -0.5, 0.1, -1.1 bps (2022, 2023, 2024): subject closed. **The OPEN of a Kraken Futures trade candle is the close of the candle before** (100 of 100, minutes and our hourly files), and it can be the hour's high or low (5 to 55 hours of 100 in 2024). Kraken spot, so results to 2021, not touched. Touched: learning's line "first trade after" (0.46) and limits' reading on Kraken's trades, both being redone, neither decided anything alone. **The live portfolio (checker, `fast/checker/CHECKS.md` part 9): confirmed, and no money in it.** None of its 15 strategies reads an open; two daily ones read a high and a low (077-01.b1, 030-03 d1): with the real trades' highs and lows 6 and 14 % of their held coin-days differ, for -0.2 and +0.6 points in 4.5 years. The two of v28 that read a high at 4 hours: 2.9 and 3.4 % of held bars differ, -0.2 and +0.1 points: no money either, the checker withdrew its warning. Not measured one by one: v28's 8 daily readers. For the operator: a line in `trading-bot/local_data/README.md` (shared, not changed here).

35. **No way of choosing ideas beats another, nor beats keeping them all, by more than its error** (direction 17, `fast/choose/RUN.md`; 748 ideas, unseen years 2020 to 2025; only the comparison counts, the ideas were written knowing these years). Sharpe of the book of kept ideas at equal risk: today's bar (t of 2) 1.44; the same with the market's part taken out 1.62, a lead that is 2022 alone; earning in falling months too 0.98; no choice 1.34; one per family 1.40 to 1.47. One idea alone gives 0.5 to 0.8 whatever the rule: **the book of many makes the result, not the choice.** Telling the two best apart would take about 24 years. Proposed to the operator, nothing changed: keep the bar; SHOW beside each idea its t without the market's part and its gain in falling months, to know what kind of bet it is. In the weak years as unseen years: taking the market out gave +37 points in 2022 (today's bar -0.5) and +5 in 2025 (today's bar +8): one says yes, one says no.

36. **The learning model's reading, recounted by checker B with its own code: the figures hold, the gain does not** (`fast/checker_b/FINAL.md`). Sharpe from 2022 after 9.5 bps:
| Filled at | Sharpe (t) | From 2025 |
|---|---|---|
| Kraken's mark at the signal (published 1.13) | 1.13 (2.4) | 0.12 |
| the mark 1 minute later | **0.71 (1.5)** | -0.17 |
| Kraken's first minute with trades | **0.70 (1.5)** | -0.05 |

    The mark is the right value but not a price one could have had at the signal: it moves 2.2 bps against us in the first minute. Two thirds is one common bet on the market; shorts pay nothing (0.20); 2023 and 2024 carry all of it. The author's own corrected line, valued at trades: 0.46 becomes 0.63 (t 1.4), one hour late 0.12, 2025 0.04. **Not to be counted as money.** The letter of rule 16 is still met (0.5, above 0 one hour late), so the rule was too kind on the fill: from now on a final reading is filled one minute after the signal (rule 16). For the bot itself one minute costs 0.4 bps of 42 (finding 32).

37. **The outlook in money, with the strategies held today** (direction 19, `fast/outlook/RUN.md`; 20,000 draws of the replay's days, brought to the live bot's swing). Won by 2027-12-31, USD, at today's size: middle (1 in 10 worst; best):
| Start | Like 2022-26 | Half of it | Like 2025-26 |
|---|---|---|---|
| 538 | 171 (31; 378) | 72 (-49; 249) | 46 (-33; 158) |
| 10,000 | 3,185 (575; 7,019) | 1,336 (-909; 4,635) | 849 (-609; 2,928) |
| 100,000 | 28,126 (2,918; 65,049) | 10,278 (-11,427; 42,100) | 5,576 (-8,515; 25,686) |

    1,000,000 USD: 0 draws of 20,000 at a size with a bearable fall. More size does not help in the two weaker worlds: at half of the fastest size the middle fall is 44 to 56 % for 971 to 3,031 USD won on 10,000. Not counted: taxes, dollar against euro, falls inside a day. It says nothing of strategies not yet found.

38. **The effects found on the old years are still true, and no longer pay** (direction 15, `fast/recent/RUN.md`, 433 variants chosen on 2022-24, none passes). Link between an idea's t to 2021 and its t in 2022-24, before costs, the market's move out: 0.63 (243 ideas; by luck under 0.26). Of the 92 clearly true to 2021, 86 of 100 keep their sign, but their average Sharpe falls from 1.86 to 0.72 before costs, and from +0.83 to -0.79 after. **About 0.4 of the size is left, under the same cost:** part of it because they were picked high. What could still be earned is therefore in the cost: many small effects held together, their trades netted.

39. **The wall is the cost, not the effects** (direction 15, second step, `fast/recent/RUN.md`; 106 small effects chosen, weighted and netted on the days to 2021 only, then 2022-24; 4 versions, bar t 3.9, none passes):
| 2022-24 | Sharpe before costs | after 9.5 bps | gain before costs, bps a dollar traded | traded a day |
|---|---|---|---|---|
| all | 2.96 | -1.90 | 5.8 | 2.41 |
| spread over 24 hours | 1.93 | 0.84 | 17.2 | 0.33 |
| moves only when far enough | 2.71 | 0.62 | 12.5 | 1.00 |
| the 41 that paid to 2021 | 2.53 | 0.30 | 10.9 | 1.14 |

    Before costs it is far above luck on years nothing was chosen on, and netting nearly doubles the gain a dollar (3.2 to 5.8 bps). After costs, nothing. It too earns when coins rise and loses when they fall, and adds nothing beside the bot (2.10 to 2.12 at best). By cost a side (Sharpe, error 0.6): at 4 bps 0.91, 1.45, 1.82, 1.57 in the table's order; at 6 -0.11, 1.23, 1.39, 1.11; 1.0 is reached at 3.8, 8.0, 7.7, 6.4 bps, but the bar (about 2.25) only at 2 bps or less. A cheaper trade helps, it does not make these a find. **So the next measure is what a patient order really costs on Kraken** (direction 5's live record; waiting costs the bot 0.2 bps over 15 minutes, finding 32).

40. **The bot's honest replay holds on Kraken's mark price, all 76 strategies** (checker, `fast/checker/CHECKS.md` part 4; same positions, 2022 to 2026-08, 20 % worst fall). A year, last trade / mark: all +55.2 / **+53.4 %** (Sharpe 1.77 / 1.72); every trade paid +42.3 / **+37.4 %**; from 2025 +14.2 / +12.9 %; daily (60 strategies) +40.4 / +40.7; 4 hours (5) +9.9 / +11.1; 1 hour (11) +11.1 / +9.0. **The hourly ones lost a seventh of their gain (part of it was an old last trade), and earn nothing from 2025 at either price** (13 to 14 points lost in 2026). Not tested: decisions taken on the mark, fills away from it.

41. **To 2021 the bot's replay is not flattered by our 25 coins** (direction 1, `fast/scales/RUN.md` section 11; same strategies and weights, only the coins change; "half to three quarters left" was expected). Sharpe 2018-09 to 2021: as it is 2.95; the 25 most traded at the time, dead ones in, 3.03; ours among them 2.85, the others, never chosen, 2.99. Gain a dollar traded: ours 52 bps, others 55; hourly 27 / 38, 4 hours 64 / 47 (flattered in part), daily 92 / 85. **So the strategies carry over to coins they never saw; a moving list is no better (+0.08, -0.28 to +0.46).** It does not free them of the choice of the STRATEGIES, confirmed on these years. On those prices the worst fall is 1.4 times deeper at equal risk (ours too): 0.21 % a day at a 20 % fall against 0.29 %, not explained.

42. **The true cost by coin and year: the bot's figure falls from +55 to +47 % a year** (direction 18, `fast/spread/RUN.md`, Kraken's public order events, days drawn at random; `cost_by_year.py`, positions unchanged, 20 % worst fall). Bps a side, 5 of fee in, as the bot weighs its coins:
| | 2022 | 2023 | 2024 | 2025 | 2026 | The bot a year | Sharpe | from 2025 |
|---|---|---|---|---|---|---|---|---|
| charged until now | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | +55.2 % | 1.77 | 0.66 |
| orders of 250 USD | 15.0 | 12.9 | 9.5 | 8.6 | 9.6 | **+47.3 %** | 1.65 | 0.71 |
| orders of 2,500 USD | 16.3 | 13.8 | 11.7 | 10.8 | 12.9 | **+36.7 %** | 1.48 | 0.44 |

    So 9.5 is right today for the bot's small orders, was too low in 2022-23, and is too low for orders ten times larger. **Rebuilt by the checker with its own code (`fast/checker/CHECKS.md` part 11): HOLDS, +47.3 % again, and both corrections run together, own costs and the mark price, give THE FIGURE TO QUOTE: +43.4 % a year since 2022 (Sharpe 1.59), +13.0 % a year from 2025, which cannot be told apart from zero; 0.10 % a day, 0.03 % from 2025, at a 20 % worst fall.** By year 42, 40, 122, 25, -2. Every trade paid: +31.6 %. 2,500 USD orders: +32.5 %. One bp more or less a side: +38.4 or +49.2 %. Orders reach 250 USD at an account of about 6,000 USD, 2,500 at about 61,000. The costs were found again on 58 moments to 1 bp. The first day of each window has no line: on the calendar +43.0 and +12.9 %. Not checked: the fee of 2022-23 (taken as 5); 2025 and 2026 rest on 4 days each. **At the moments the bot really trades the cost is the same** (5,300 of its own orders beside random days: ratio 0.97 to 1.02; +10 % was the mark), and the side it trades is not thinner. The outlook (finding 37) was drawn with 9.5 everywhere: its first column is a little high.

43. **From 2022, no difference is seen between our coins and others on large and settled ones; the others do less well among small new ones; a moving list is not worth a proposal** (direction 21, `fast/moving/RUN.md`; the replay's 70 strategies of 2022-24, same weights, costs in; the checker remade seven strategies, two of them hourly, the lists and the account of every line: HOLDS, `fast/checker/CHECKS.md` part 10).
| 2022-24 | Sharpe | 2022 | 2023 | 2024 |
|---|---|---|---|---|
| our fixed 25 | 1.99 | 1.45 | 1.99 | 2.68 |
| settled coins, ours and others (4 quarters among the 25; a second look, its rule fixed) | 1.82 | 1.66 | 1.62 | 2.26 |
| the 25 most traded at each date, dead ones in | 1.60 | 1.51 | 1.39 | 1.97 |
| of these, the ones we did not pick | 1.18 | 1.23 | 1.18 | 1.22 |

    - Moving less fixed: -0.39 (-0.87 to 0.04; +0.2 was the mark). Not proposed.
    - On settled coins no difference is seen (others 1.72, ours 1.66, error 0.45; without SOL alone the others are at 1.36; 1.82 and 1.99 cannot be told apart either), and on the 12 most traded (25.9 bps a dollar each). The gap sits in places 13 to 25 and in young coins, where ours were picked in 2026 knowing they would last. Most errors hold 0.
    - **With most of the choice of the coins taken out, the bot's Sharpe of 2022-24 reads 1.6 to 1.8 instead of 2.0**, above 0 each year. (Corrected 2026-12-24: not free of it, 125 of the 300 seats of the 1.60 were ours; the coins we did not pick give 1.18. See finding 61.) Not free of the choice of the strategies, confirmed on these years.

44. **Three ways of measuring today's cost agree: 8.4 to 9.6 bps a side for the bot's small orders** (order history 2024-26, finding 42; live pictures of the first minute, 7 full hours of a quiet night, `fast/exits/first_minute/`: 8.8 over 25 coins, BTC 5.2 to ATOM 18.6 and GRT 18.8, no dearer than at minute 30, 10.6 in agitated hours; live record, `fast/limits/live/`: 8.4 for 25 USD). **Patient orders** (left at the best price up to 60 minutes, then at market, unfilled ones in; 2,284 paper orders in 4 hours, NO conclusion under 24): 3.2 as the rule was written, 6.5 when only trades prove a fill (a reading added after the first figures); following the price 4.8 and 8.7. Unfilled orders cost about 50 bps each. Only real orders could settle it. **Money taken by a trade of 1,000 USD or more is back in about 20 seconds** on 5 large coins (613 trades, 33 minutes), not known on thin ones.

45. **What each lever is worth in money** (direction 27, `fast/savings/RUN.md`; corrected cost; from 10,000 USD with 300 a month, 3 years, 20,800 put in; won, middle, 1 in 10 worst in brackets):
| | Like 2022-26 | Half as good | Like 2025-26 | Worst fall, middle |
|---|---|---|---|---|
| as it is | 16,840 (6,865) | 6,417 (-546) | 4,800 (151) | 13 to 19 % |
| 100 more a month | 18,586 (7,528) | 7,085 (-689) | 5,263 (41) | same |
| 10,000 more at the start | 27,395 (10,885) | 10,087 (-1,179) | 7,299 (-180) | same |
| costs of 6 bps | 22,556 (10,861) | 8,320 (767) | 7,973 (2,656) | 11 to 18 % |
| size x 1.6 | 30,994 (10,725) | 9,815 (-1,599) | 6,805 (-667) | 21 to 30 % |
| a second book as good and unlinked, same total swing | 29,354 (15,538) | 10,557 (2,255) | 7,825 (2,460) | 11 to 17 % |

    A second, unlinked book is worth most, and none exists; a lower cost is next, and improves every bad case without more risk; a larger size worsens the bad case in the two weaker worlds. From 538 USD alone what counts is the money put in: with 100 a month for 5 years, 6,538 put in, 7,881 / 2,782 / 2,022 won.

46. **Taking the market out of the bot moves its gain from rising months to falling ones; it makes none** (direction 25 a, `fast/falling/hedge/RUN.md`, 4 variants, none kept). 2022-24, gain a month, falling (20) / flat (8) / rose over 5 % (11): the bot +0.70 / +1.84 / +10.36 %; less an equal position on the 25 coins +2.93 / +2.05 / +6.63 %, Sharpe 2.70 against 2.32, worst fall 10.0 % against 14.6. It met its three conditions, then failed its author's attack: over all years no better (-0.07 of Sharpe), and at equal fall less a day before 2022. Of use only to someone who wants smaller falls. The 106 effects less the market: 0.61 and 0.80. **The bot does not lose in falling months (13 of 20 above 0), it earns little there.** `bot_daily.csv.gz` has no line for the first day of each window (18 days, 2019 to 2024): being checked.

47. **Leaving out or lightening the dear coins does not help** (direction 24, `fast/dear/RUN.md`, 2 variants, true costs of the quarter before, 250 USD orders). 2022-24: the bot 2.11, left out 2.09, lighter 2.09 (+0.10 asked); random deals do as well. The dear coins are 3.6 % of the money traded and not poorer before costs (55.6 bps a dollar against 32.9, +/- 18). With 2,500 USD orders +0.08, better than 98 random deals of 100, under the mark: to look at again only if orders grow to that size.

48. **No idea we have really earns when coins fall, beyond selling the market blindly** (direction 25 b and c, `fast/falling/pool/`, `fast/falling/half/`; 748 ideas, long and short sides apart, chosen on past falling months, judged on the next unseen year, 2020 to 2025). Points a month, falling (31) / flat (15) / rising (26): shorts chosen so +2.71 / -2.16 / -4.37; plain short +3.17 / -1.00 / -7.33; longs chosen so +1.27 / 0.30 / 1.61. The market out, nothing is left (t 0.3, 1.1). A past gain in falling months finds a side, not a skill. **Half of the bot's risk taken from there: 37 % a year instead of 95 at the same worst fall** (levels flattered), +2 points in a falling month, better in one year of six (2022). **The lack is not a bet that pays when coins fall, selling does that; it is a bet that does not lose in the other months.**
    Correction to finding 35, same conclusions: 16 of the 748 records held a coin whose account went to 0 or under; cleaned, the books give 1.46, 1.62, 0.99, 1.32, 1.43, 1.51. **For the operator: the engine lets a coin's account go under 0 and trades on;** example: record 025-03...b1, DOGE short, 2020-11-24, account -82 of 1,000, back to 183 the next day, where an exchange would have closed it for good. **None of the bot's strategies is touched** (0 of the 15 live, v28's 36, the replay's 76), but some come near: one coin's share in one strategy fell to 26 % live (032-01...d2 on BCH, 2026-08-21, -61 % that day, position 2.05 times its share), 16 % in v28, 13 % in the replay; table in `fast/falling/pool/tables/bankrupt.json`.

49. **The order book says a little about the next day, the other way round from the usual tale** (direction 29, `fast/depth/measure.md`; Binance, 25 coins, 2023-24, a measure, no gain yet). More buyers' money than usual within 1 % of the price comes before a FALL of the market: link with the next day -0.077 (3.4 errors; 2023 3.1, 2024 1.9), its own last moves taken out; in months when coins fall -0.072, rise -0.053: it does not live on rises only. Next 24 h of the average coin -23 bps after the fifth of hours with most buyers' money, +33 after the least (fifths cut knowing the years). Weak points: weaker in 2024; without its 20 best days -0.017 (0.9). Between coins too small for its cost. **12 rules tried on 2023-24: none passes** (t 2.9 asked). Best t 2.52 is mostly being long in rising years (link with the market 0.83). The honest one, the market against its book held 120 hours: Sharpe 1.26 (t 1.73; 1.16 and 1.35), 1.11 at 15 bps, link with the bot 0.01, +10.4 bps a day in falling months: two years cannot prove it. Three reasons written before (a crowd waiting to buy the dip): none holds. As a condition on the bot's bets (13th and last): +0.104 of Sharpe for +0.10 asked, then fell to its attack (one quarter brings most of it, -0.09 without 20 days): nothing to propose. Next: that one rule on Kraken's own books of 2022, a year not read for it, if its book follows Binance's.

50. **A patient order saves nothing on quiet coins** (direction 28, `fast/queue/RUN.md`; direction 5's paper orders on 60 past hours of 2024 to 2026-08, 12 coins, each fill proven by its place in the queue). Saving against the market at once, bps: all hours 13.8 +/- 14.3 at 15 minutes, made by one crash hour (2025-10-10 22:00 UTC); without it, a decision taken after seeing it, -0.5 +/- 0.9, and -4.0 +/- 2.4 at 60 minutes. The live record's kind reading is 2.7 bps too kind, its strict one 0.8 too hard. The live record (7 hours, 3,484 orders, proven fills) now says the same: all coins -0.7 at 60 minutes (it was +1.9 in the first table, finding 44: replaced), busy coins +0.4 to +0.8 (errors 0.7 to 1.9), nothing told from 0. So no recording is proposed; the busy coins' last table comes at 16:00. (A slip, harmless: one final coin's traded amount, QNT, was seen in Kraken's public list; no price, nothing used.)
    **In a crash the live bot's order can be filled up to about 20 % from the mark, or not at all** (`fast/queue/market_orders.py`; my first note, "it would not pay a mad price", was wrong). Kraken's reference: `mkt` is "an immediate-or-cancel order with 1% price protection"; in Kraken's own history that 1 % is counted from the best price of the other side (94 of 100 of 2,530 market orders), not from the mark. In the crash hour of 2025-10-10 22:00 UTC, on ALGO, LDO and ONDO, 254 of 369 market orders were filled, 71 of them over 10 % from the mark, the dearest 19.2 %; a second barrier refused 67. The bot's code looks at no distance before sending (`trading-bot/live/kraken.py`, `send_market_order`). One hour, three coins; not known: what the host runs. What it is worth in money: finding 52 (little).

51. **The bot's daily strategies do not earn outside coins** (direction 22, `fast/elsewhere/RUN.md`; 58 of them unchanged, 11 markets: metals, oil, gas, two indices, three currencies; 2005 to 2024, 9 bps a side). Sharpe -0.70 (error 0.22), under 0 in 4 stretches of 4; 0.21 before costs: 2.1 bps earned a dollar traded for 9 paid. 26 markets: -0.40. In months when coins fall -1.20 % (12 of 38 above 0). Beside the bot 2.12 becomes 1.50. So they are bets on coins, to be sized as such, and not the second, unlinked source. With prices stretched to the coins' swing: worse (-1.39; before costs 0.20, the same): their smaller moves are not the reason. It says nothing of strategies made for these markets.

52. **A check before sending is not worth building; the crash danger is real and small in money** (direction 30, `fast/crash/RUN.md`; the bot's 104 orders in the 18 most violent hours since 2022-03, real books, Kraken's real limits, size of a 20 % worst fall). Lost against the mark, all together: 0.116 % of the account at 10,000 USD (0.063 charged by the replay), 0.136 at 100,000; checks at 1, 2, 5 % save 0.00 or cost. All orders filled at the first sending, the farthest best price 1.9 % from the mark. Partly luck: the daily strategies trade at midnight and none of the 18 hours is midnight. If such a crash fell there: about 0.5 % of the account, 1.5 % on a heavy midnight (0.2 and 0.5 with a check); one such hour in 4.4 years, one chance in 24. One true crash in the sample.
    **What the positions already held cost** (`worst_hours.py`, replay at true costs, hours read from close to close, positions as the day's average for the fast strategies: link with the real days 0.89). Shares are the same at 538 and at 10,000 USD:
    | | At today's swing | USD on 538 / 10,000 | At the size of a 20 % worst fall |
    |---|---|---|---|
    | Worst hour (2026-08-22 05:00 UTC) | -5.6 % | -30 / -560 | -8.5 % |
    | Worst day (2022-11-09) | -7.3 % | -39 / -730 | -11.0 % |
    | 2025-10-10, the crash: worst hour (21:00); the day | -2.2 %; -2.6 % | -12; -14 / -220; -255 | -3.3 %; -3.9 % |

    Inside an hour it goes deeper: on 2026-08-22 BCH's mark fell 12 % then closed the hour 6 % down. So held positions cost 50 times what the orders do, and that is the bot's ordinary risk, set by its size.

53. **More coins do not help since 2025 either** (`fast/later/more/RUN.md` part 2, daily strategies, 135 added coins, 60 a quarter): Sharpe 0.29 together against 0.75 ours alone (-0.45, error 0.25); 2022-24 -0.38 (0.13). 1,000 euros on one coin for a year: ours 15 (6), a coin taken by rule -3 (4). The bot gained in 18 of 25 of their doublings, not in all as 2022-24 suggested. Our coins were picked alive in 2026: what that choice is worth is being measured (`later/choice/`). Correction: about 8 of the 17 euros of gap come from the cost rates (ours measured, theirs assumed); on one scale ours bring 7 (13), the added -2 (10).

54. **The bot's fall bets at the hour instead of midnight: mark missed, left at midnight** (`fast/falls/RUN.md`): Sharpe 1.76 to 1.89 since 2022, 2.95 to 2.43 in 2018-21 (12 March 2020 alone). The fact B19 stands; the bot's own bets, largest on the deepest falls, are not the way to take it.

55. **What a cheaper trade is worth** (`fast/price/RUN.md`, first part): learning in agitation 0.11 % a day at Kraken's cost, 0.27 (0.07) at 5 bps, but a worst fall of 41 % there (0.12 at a 20 % fall, the bot 0.16); the whole bot 0.115 to 0.150. Kraken's fee falls only from 5 million USD traded in 30 days.

56. **A small bet of fixed size on shared falls adds little to the bot** (`fast/falls/RUN.md`): +0.07 of Sharpe since 2022 (error 0.06), 0.0066 % a day, nothing at equal worst fall; at the live size 18 dollars of 100 are new money. Four years of new falls to prove it: not written down as a rule.

57. **Bot and learning together, even with trades at 5 bps: not kept** (`fast/price/mixed.py`, rule of `size/mix.py`, filled a minute late): +0.12 of Sharpe at 5 bps, +0.02 at 6.5, -0.29 at Kraken's cost; +0.2 asked. Finding 55's learning figures are at the price of the signal; a minute late they are smaller.

58. **A failed rise says nothing; the bot's shorts are not its weak side; plain following pays nothing since 2021, in good years or hard** (`fast/failed_rise/RUN.md`, A37, A39, B33). The first reading said coins at a new high fall behind in the hard years (A38): weakened by the checker, then withdrawn by its author.

59. **A coin at a new 20-day low keeps falling behind: true before costs on coins that did not find it (+13.8 bps a day, 2.6 errors), nothing after (+2.0, 0.4)** (`fast/failed_rise/RUN.md` section 7, 1 rule judged once, missed).

60. **A cheaper exchange is a small saving for the bot (about 5 points a year at Hyperliquid's price, 20 % worst fall), not a door to frequent trading** (`fast/price/RUN.md`, fact C16): what trades often is stopped by cost, and in 2025-26 is not shown to pay at any of the three places.

61. **The bot's past figures are flattered by its coins, by more than we said** (`fast/later/choice/RUN.md`, first reading; checker: 3 to 6 tenths of the daily strategies' 2022-24 gain, part 19; daily strategies, 1,000 euros on one coin for a year). Against coins that looked the same at the time (history, money traded, delisted ones in): prices alone, ours +25 (error 9) in 2022-24, +8 (10) in 2025-26. Net on one cost scale: 36 against 15, then 3 against -2; Sharpe 1.41 against 0.68, then 0.14 against -0.14. Our coins rose more than their likes (16 points a quarter), the mark of picking in 2026 among the living: about 11 of the 25; the other 14 (4) may be strategies fitted to these coins. Neither part can be counted on ahead: **the level of the alike coins is the fairer guide.** Against it: on settled coins finding 43 saw no difference (1.66 and 1.72, error 0.45). **Settled on 25 December (`LONG.md`, one reading; checker: HOLDS, part 28): compared with coins traded as much over 12 months too, the gap of 2022-24 is 17 (error 10), over 24 months 9 (10): not told from 0, nor shown to be nothing. To be said from now on: "flattered by 9 to 22 euros of 37, not proven".**

62. **Ideas written for other markets: no second book** (dig 11, `fast/second_book/RUN.md`; 13 variants, 1 reading from 2022). 8 of 12 are true before costs to 2021; two pass after costs (12-month trend 0.52, stocks in winter 0.49, mostly holding stocks). The trend, read once on 2022-01 to 2026-08: Sharpe 0.18 (error 0.47), beside the bot 1.77 to 1.60 (+0.2 asked). An idea unlinked to the bot needs 0.42 alone to leave it where it is, 0.86 to add 0.2: few public ideas have that, one at a time.

63. **The replay's coins are not the live bot's: on the 19 they share, +36 % a year instead of +47** (`live_coins.py`, own costs, last trade, 20 % worst fall; checked, part 20: at the mark +31.8 against +43.0). Sharpe 1.50 instead of 1.65, and since 2025 0.36 instead of 0.71: ZEC, XMR and four others are not traded live. The live bot's five other coins are not in the replay.

64. **Why the market comes back after a shared fall: not known; forced sales, our guess, are not shown to be the reason** (dig 12, `fast/falls/forced/RUN.md`; 158 falls; checker: HOLDS, part 24): forced sales are 30 times more frequent in these falls, but the return does not grow with their part (-0.06, error 0.08). The fact (B19, A23) stands without a reason.

65. **The eight true ideas of other markets held as one book: not enough, closed** (dig 11, variant 14, one frozen reading, `fast/second_book/RUN.md`; checker: HOLDS, part 22). Sharpe to 2021: 0.79 at no cost, 0.57 at Kraken Futures' costs of that evening (0.86 asked); chosen only on the years before each: 0.35; 2018-21 alone -0.03; beside the bot 2.62 to 2.47. Their links (mean 0.16) are what stops them: 6 such ideas would do if truly unlinked. 2022 on not read. (Volumes of finding 21: the S&P 500's contract is PF_SPYXUSD; PF_SPXUSD is a coin.)

66. **Kraken does not follow Binance by seconds** (dig 13, `fast/follow/RUN.md`; 1,003 moves on BTC, ETH, GRT, CRV; checker: HOLDS, part 23): 86 to 99 of 100 of a move is there when it is complete on Binance. Taken 2 s after it loses 9 to 114 bps a dollar, every year of every line; 0 of 32 cells pass.

67. **Being paid for waiting, with Binance as the true price: no** (dig 14, `fast/quote/RUN.md`; 7 coins, 242 proven windows; checker: HOLDS, part 23): -7 to -17 bps a round, 0 of 7 coins pass. The first instant is positive, nothing is left after one second.

68. **Families of strategies: no memory shown, and no split in money in 2025-26** (dig 15, `fast/families/RUN.md`; not checked). Link of a family's year with its next, to 2024: +0.13 (error 0.32); no variant written, equal weights stay. The followers' trend part lost since 2025, the same strategies held whole did not.

69. **The learning model taught on what is left after 5 minutes: mark missed** (dig 16, `fast/learning/lasting/RUN.md`; 3 variants, 1 passes to 2021, not blind from 2022; not checked): beside the bot 1.74 to 1.67 (+0.2 asked). It reads mostly the market and the clock: one bet on all coins, paid at the small coins' cost. That bet held on the 5 coins cheapest for their moves (1 variant): Sharpe 0.18, beside the bot 1.74 to 1.50: no; cheap coins move less by as much as they save.

70. **v28 against v8 on coins that looked the same as the bot's at the time: PARTIAL; checker on the same 28 strategies: HOLDS** (`fast/later/two/RUN.md`; 28 strategies of 42; the full reading decides, about 05:00 Paris on 25 December). v28 less v8, net, equal swing, 1,000 euros on one coin for a year: +43 (error 30) on alike coins, +10 (32) without 2022; +14 (36) on the bot's own 24. The line that would change the choice (at or under 0) is not met; v28 is not shown better there either. **Checker, on the bot's own 24 coins, each coin's own cost and trades netted, euros a year on 1,000 (error):** v28 less v8 at equal swing +40 to +47 (34), without 2022 +4 to +10 (36); 2022 is above 0 in its four quarters, 2023 under 0 in its four. Levels of 2025-26: v8 -2 to +2 (56), v28 +49 to +52 (60); the author's -53 and -10 left out the coin-days without an alike coin and overcharged costs. **FULL reading (05:09, 25 December, 42 of 42 strategies; the checker's word to come):** v28 less v8 on alike coins, equal swing, net: 2022-26 +32 (31), 2022-24 +20 (45), 2025-26 +55 (28), without 2022 +3 (33): the line that would change the choice (at or under 0) is not met, v28 is not shown better. Before costs it leads by +107 (28): same gain a dollar (0.26 %), 2.6 times the trading; costs take 75 of the 107. Netted, one order a coin: +39 to +63 on alike coins, +39 to +58 on the bot's. v8 is, if anything, the more flattered by our coins (-29, error 20). **FAULT FOUND (05:13, the checker): in these files six 1-hour and 4-hour strategies (12 % of v28's weight) have no row in 2025-26 on the bot's coins; every figure above with 2025-26 inside is held back until mended. 2022-24 has no hole.** **MENDED (05:59; every strategy, coin and window accounted for; it replaces every figure above): v28 less v8 on alike coins, equal swing, net: 2022-26 +18 (31), 2022-24 +17 (43), 2025-26 +20 (34), 2026 -69 (30), without 2022 -13 (33). The line that would change the choice is not met, by 0.6 of an error only; v28 is not shown better, and looks weaker than before. Before costs +103 (28).** v8 is, if anything, the more flattered by our coins (-31, error 20). **Checker on the mended files: HOLDS (+18.6 (31); by year the same); the verdict of finding 74 does not move.** On the bot's own coins this line is -13 (37), the checker's at live size +55 (52): two ways of charging costs, both inside their errors; no sign to be quoted alone.

71. (Replaced by finding 74.) **What trades live, on its own coins, at its own size: first past figures, PARTIAL** (checker, `two_live.py`; 28 strategies of 42, Binance's perpetual prices, own costs, netted, no stop; both portfolios chosen knowing these years). % a year of the account, compounded, 2022-26: v8 +23 to +24, v28 +25 to +27; 2025-26: v8 -1 to 0, v28 +7; worst fall v8 18 % (in 2025-26), v28 9 to 10 %. v28's lead in gain is 1.2 to 1.4 errors, nearly all of it in 2022. Being remade on the prices the bot decides on, with all 42 strategies. **The smaller worst fall is not told from luck** (`two_falls.py`): v28's is the smaller in 95 of 100 paired redraws at live size (97.5 asked), 80 at equal swing; fair middle guesses 11 against 17 %, not 9 against 18; v8's is one slide, 23 July 2025 to 17 May 2026. Solid: v28 swings a fifth less at its live size (0.69 against 0.86 % a day), which trading v8 smaller would give too. **OVERTURNED IN PART (03:45, 25 December; the checker's own run: 42 of 42 strategies, the bot's joined prices, netted hour by hour, the mark, 2025-01 to 2026-08):** euros a year on 1,000 of account, 2025-26: v8 -6 (89), v28 +85 (129), difference +91 (86); 2025 +206 (76), 2026 -81 (126); without the 10 best days of 608, -56. Compounded: v8 -1.5 %, v28 +7.4 % a year. **Worst falls 19.2 and 18.3 %: v28's is NOT smaller.** The 14 strategies missing before are 16 % of v28's weight, 19 of the 43 % of the account it trades a day, and lose 39 a year after costs; its 8 hourly ones -7 a year (2025 +93, 2026 -158). 2022-24 still rests on the partial files.

72. **Touches what trades live: Kraken Futures' books empty for one to two minutes at 22:00 UTC, every evening since about 10 June 2026** (`fast/exits/RUN.md` section 8, fact C20; checker: HOLDS, part 25). The middle coin costs 31 bps a side instead of 10, a thin coin up to 19 %. Only hourly strategies send orders then: little money on average, one bad order possible. The live fills of 9 to 23 December 2026 (336, read by the design session on the operator's word): none at 22:00 UTC, one order refused at that hour (SHIB, 18 December): v8 has not paid for it. **Counted by the checker (part 27; 2025-01 to 2026-08, live size): v8 274 orders a year at that hour, extra cost 0.04 % of the account a year: a note on the live card; v28 1,123 orders, 0.19 % a year, OVER the mark of 0.1 % set beforehand: if v28 ever trades, its orders of 22:00 UTC should wait 2 to 4 minutes.** (Largest single order at August's worst price: 0.012 and 0.006 % of the account.) Nothing live was touched.

73. **Patient orders: closed, nothing to gain on busy coins either** (`fast/limits/RUN.md` finding 16; 24 hours, 7,156 paper orders, proven fills): -0.03 bps (error 0.63) at 15 minutes; BTC, ETH, XRP asked once more on new hours: 1.05 (0.73), under the 2 errors asked. Christmas Eve only.

74. **v28 against v8, the checker's verdict (25 December, 05:16): NO DIFFERENCE SHOWN** (`fast/checker/CHECKS.md` part 26). Each as it is, live size, the bot's 24 coins, own costs, one netted order a coin, the mark; 2025-26 its own run of the 42 strategies on the bot's prices, 2022-24 the author's files (whole there). Euros a year on 1,000 of account (error):
| | 2022-26 | 2022-24 | 2025-26 | 2022, 23, 24, 25, 26 | % a year, 2022-26 / 2025-26 | worst fall |
|---|---|---|---|---|---|---|
| v8 | +227 (111) | +357 (146) | -6 (90) | 20, 487, 563, -9, -3 | +23.8 / -1.5 | 19.2 % |
| v28 | +310 (127) | +435 (166) | +85 (130) | 240, 347, 717, 198, -84 | +34.0 / +7.4 | 18.6 % |

    v28 less v8 at equal swing: +55 (52), one error where two were asked beforehand; without 2022 +16 (61); without its 10 best days -2. Worst falls: a draw. On alike coins without the hole of finding 70: +13 (39). **Before costs v28's lead is real: +149 (49);** costs take two thirds, its 8 hourly strategies making six tenths of them (+163 before, +65 after, 2022-26; in 2026 they lose before costs too). A true lead of v28 up to about 160 euros a year, or of v8 up to about 50, could hide. Both were chosen knowing these years and coins: every level is flattered.

75. **Could v28 trade less? Little to spare** (dig 17, `fast/band/RUN.md`; observation on the checker's bar-by-bar positions, 2025-01 to 2026-08, no variant; not checked). It trades 40 % of the account a day and pays 12.8 % of the account a year in costs (v8 14 and 4.5). A band of 10, 20, 30 % of a coin's usual size would spare 2.0, 5.7, 12.5 % of its dollars: at most 1.6 % of the account a year, less what the skipped orders bring. Small orders about pay their cost (+0.6, -1.1 bps after cost; the larger +10.8, errors 4 to 8). 10 % of its dollars are orders of 00:00 UTC taken back at 01:00. Stopped there: the mark needs 2022-24, about ten hours of engine; to be taken up only if v28 is chosen.

76. **Holes in the common records on spot prices, found by the completeness check of dig 18 (checker: HOLDS to the figure, part 29):** 3,757 of 80,325 coin-windows have no row and no reason valid today; of what v28's replay held, hourly 28 % missing in 2018-21 and 43 % from 2022, 4-hour 8 and 14 %, daily 3 and 2 %. A missing coin counts as 0. Touched: the choice of v28, its committed honest figure, the replay to 2021, comparisons of spot with joined prices. Not touched: every run on the joined prices from 2022, so the figures since 2022 and finding 74 stand. The missing ones are run in `fast/pull/`, nothing shared is written over. **Why:** every hole is in a record made on or before 2026-12-05 (none in the 52 books made since): 9 coins got their hourly and 4-hour files only that day and only v8's 4 short-bar records were made again; most hourly files stopped at 2025-12-31 then; the warm-up asked was longer before 2026-12-04 (topic 62). The workflow makes no new hole, but nothing makes an OLD record again, nor says so, when data are added or a rule changes: that is the fault to mend, on the operator's word (a topic card once its effect is measured). **EFFECT (08:30; same strategies and weights, the missing runs made, 0 hole left; the checker ran all 1,340 of the held strategies itself, its figure committed before it opened the author's: 36.5 % again): v28's committed honest figure falls from 67.6 to 36.5 % a year at a 20 % worst fall, Sharpe 2.12 to 1.94 (engine's costs): 2.88 to 2.84 in 2018-21, 1.89 to 1.76 in 2022-24, 0.51 to -0.09 in 2025-26.** At about our own costs: 3.00 to 3.07, 2.25 to 2.34, 0.94 to 0.60; 2022-26 1.76, the same as the joined runs. **Why half:** the average day hardly moves (1.63 to 1.61 bps); the worst losing stretch is half as deep again, so the same 20 % allows a size of 5.55 instead of 9.23. Redrawn, the whole records give 20 to 92 % a year; whole is the lower in 99 of 100. Nearly all from the hourly strategies. Of our facts, B3 moves most; the "to 2021" side of B5, B11, B12, B14, B15, B27, B29, B31 to B33 moves little (bot's Sharpe +0.07, link 0.99). Whether today's rules still choose v28 on whole records: about 13:30. **215 of the register's 291 common records are incomplete: (test 3 of v28, "BETTER" than v8, had no such hole: deduced from the price files, its records being gone) all are being made again in full by four sessions, outside the shared folder (work 19, `fast/whole/`).**

77. **A standard pull towards the average of its kind would have refused no strategy** (dig 18, `fast/pull/RUN.md`; one variant, no race: the two portfolios are the same at 24 dates of 24). Hourly ideas are bad on average (yearly Sharpe -0.6, 104 ideas) but so unlike one another that the formula believes a good record. **The reason, read:** Sharpe before being picked, announced by the pull, and over the next 4 months: daily 1.13 / 0.90 / 0.65 (0.19), hourly 1.05 / 0.91 / 0.34 (0.26): hourly ones did worse once picked by 0.32, 1.3 error, not shown; the pull announces the same for both, so it foresees nothing.

78. **v8's own final test, read again on whole records: it still passes** (`fast/later/final_v8/RUN.md`; 163 of 1,766 coin-windows were missing, 9 %, 162 run; checker: HOLDS, all windows run again, part 30). December's five checks: Sharpe 1.479 to 1.496, less holding 1.104 to 1.101, lowest with one window out 1.376 to 1.396, Calmar 1.312 to 1.362, trades a day 1.42 to 1.51. 2026 is worse: -0.52 to -0.77. Spot prices, spent coins, to 2026-08-31: it says v8's long record is real, on coins it was not chosen on, and not made by the holes; **not that v8 still works:** on these coins too it has made nothing since January 2025 (-0.2 % a year, error 5; 20 months as poor come 2 times in 100 from its days to 2024, though one earlier stretch was as poor and it recovered), and the test would have passed with a 16 % loss over them (topic 86).

79. **The cost our backtest charges nine coins is a default, not a measure, and it hides almost nothing** (`fast/recost/RUN.md`; 290 of the 291 records, one reading, expected numbers first; not checked by the checker). ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE have no measure in `cost_model.json` and are charged the default, 23.2 bps a side; we measured about 13 for an order of 250 USD (the table stands for 10,000 USD, topic 38: part of the gap is the size). At our cost 152 records pay instead of 145: 7 turn, 5 bets, all by a hair (refused again at 1.05 to 1.15 times our cost), none held by v8 or v28, none lost. So the nine coins are to be measured because a default is not a measure, not to find ideas. Two facts worth more: of 145 refused, 59 would pay if trading were free, and 7 at our cost: a cheaper way to trade is worth more than a better guess of the cost; and in 2022, 174 of 290 lose before any cost: the hard year is the kind of year, not the cost.

80. **"Is it real" is not the same question for every idea, and four confirmed books in ten would not reach the line on one common question** (`fast/twins_step5/RUN.md`, topic 88; checker C, own code: the count HOLDS, the list of which books fail does not, `fast/checkerc/STEP5_DAYS.md`). Two plans that place the same bets on the same data disagree 14 times in 100. The largest lever: tests that count each coin of a day as its own evidence (139 books, middle t 4.46; 1.96 for the same books with a day as one). Of 208 books confirmed on the common record, 75 to 111 (first count: 88) do not reach 2 when a day counts as one, by the way bets are counted: 58 fail in every way tried, 77 pass in every way, 73 depend on it. The first count read bets on one start of a fixed grid, which alone moves 97 of 159 books across the line: it cannot say WHICH book fails (one of v28's, read 0.46, is at 3.3 to 4.1). Under 2 in every way: 1 of v8's 15 (026-04, heavy week-end falls) and 5 of v28's 36: not sure alone, not refuted. **Does the stricter answer pick what goes on earning? Not shown** (`twins_step5/later/RUN.md`, done again without the grid): t to the end of 2021, money after it to August 2026: strict group less the group that passes only its own test, in Sharpe: -0.08 (0.15) counting every bar with a forecast, +0.08 (0.13) counting new bets. This sample cannot settle it: books weak to 2021 were kept only if strong after, which turns any link upside down. What says something in spite of that: a book's own past Sharpe (rank link +0.50 (0.20) and +0.48 (0.09) in two samples), mostly by leaving the worst third. To settle: 100 plans drawn at random, refused ones in (under way).

81. **The 215 incomplete common records are whole again, and the strategies we trusted hold** (work 19, `fast/whole/`, eleven sessions, about 4 hours; expected turns written before each part; every record complete, the days the old ones had come back the same but for causes named in each part). Of 430 answers 18 turn: "is it real" 11 (7 to confirmed, none lost), "does it pay" 7 (all lost). Both answers yes: v28 and its replay 22 of 65, then and now; the 79 others that had both, 77; of the 71 that had failed one, 2 gain both (71 re-read: luck is not excluded). The two lost stand on the line: one passes at PEPE's true price (topic 87), one at our cost by 0.003. **What the holes did:** on hourly and 4-hour bars 34 records of 35 have a lower Sharpe once whole (middle -0.14), 29 a lower Calmar (-0.30), 31 a higher t; on daily bars nothing (180 records, middle 0.00). Cause: the windows that came back are mostly nine coins charged the default cost (finding 79). The short-bar strategies were flattered in money, not in proof.

82. **On whole records today's rules do not choose v28** (`fast/pull/RUN.md`, part b, first half; both choices solved to optimality, the committed records give v28 back exactly; checker, from the other machines' records: HOLDS, the same 33, part 31). 33 strategies, 24 of them v28's: 12 leave, 9 enter. 10 of the 12 leave as near copies of another candidate now held, 2 hourly ones are refused (they lose when the market falls calmly). The shape hardly moves (weight on daily, 4-hour, hourly bars: 0.69, 0.05, 0.27, for 0.67, 0.05, 0.28). So the holes changed the names, not the kind of portfolio. **In the checker's words: with the missing results in, three of v28's 36 would not be there, two hourly ones shown to lose and one 4-hour one that repeats others; the other changes are near copies swapped by a tie-break.** v28 less those three is a largest set too; the daily gains of v28 and of the new choice have a link of 0.97; leaving out one window of 32 changes 3 to 11 of v28's names. **The replay without hindsight, today's rules run again at each of the 24 dates on whole records (all solved to optimality; checker, own code and the other machines' records: HOLDS, 43.7 %, 1.956, 2.85 / 1.71 / -0.02): +43.6 % a year at a 20 % worst fall, Sharpe 1.96** (committed: 67.6, 2.12; the committed names on whole records: 36.5, 1.94). Sharpe by period 2.85, 1.71, -0.02 (committed 2.88, 1.89, 0.51): in 2025-26 the change is -0.53 (0.22). The average day does not move (1.61 bps for 1.63); the 2023 fall is deeper, so the size allowed is smaller. So on whole records the rules, played without hindsight, have earned nothing since January 2025. **To be said as "about 45 % a year give or take 7, Sharpe about 2, and about nothing since January 2025"** (checker, part 34, 40 walks with equal or nearly equal sets drawn at each date): 36.5 to 51.0 % a year, Sharpe 1.88 to 2.10, 2025-26 between -0.12 and +0.28. Which near copies are held does not matter, and the rule's tie-break ("move together least") earns nothing that shows. **v28's test 2 on whole records: it still passes its five measures** (Sharpe 2.38 for 2.46, over holding +1.31 for +1.40, one window out 2.27 for 2.36, gain on worst fall 2.08 for 2.91; +51 % a year at a 20 % fall for +79); it reads v28 on the years it was chosen on, so it says less than the replay. **The rule in force against the one before, whole records:** +43.6 % a year (1.96) against 29.3 % (1.46): +0.50 (0.17) of Sharpe, +0.55 on the committed records: the rule's choice did not rest on the holes. No portfolio is named or proposed.

83. **v28 against v8: December's test 3 was made on complete results and stands (BETTER, lead +9.5 points a year, one error 3.2); since 2023 it shows no difference between them** (checker, part 32, own code; first reading in `fast/pull/RUN.md`). December's test had no hole: its yearly figures come back to 0.1 point in 2016-21 and 0.0 in 2025-26. The first reading of this finding (+7.4, v28 at 59.5 % a year for 63.6) is WITHDRAWN as a correction of test 3: its days since 2022 were on Binance's prices, where v28's worst fall is a little deeper (21.4 for 20.1 %), so the rule gives it 6 % less money in every year. Where the lead comes from, 2025-26 on the bot's prices: since 2022 +27, -15, +12, +18, -11 by year; from 2022 sized again +8.1 (4.9); 2023-26 +2.0 (5.4). Better by the test's rule (one error), not shown at two from 2022 alone: finding 74 again. Not run: 2022-24 on the bot's prices (5 to 6 hours; it cannot change the reading). The 33 chosen on whole records are v28's twin (days linked at 0.97). Who earns when the market falls: finding 84.

84. **Nobody earns when the market falls and keeps it the rest of the time** (`fast/fall_months/`, 24 falling stretches from 2018 to August 2026, the average coin under -10 % a month; definitions committed before; our costs; the link between past and later falls checked: holds). v28 is not an insurance: it leads v8 by +1.2 points a stretch (1.0), in 14 of 24, and by -0.6 (1.7) in 2023-26; both stand still in falls. Its 2022 lead: two strategies of 42 make half of it, and 10 of its 18 points came in falling months. Of the 291 whole records none since 2022 earns in falls (2 errors) with the rest of the time above 0. Earning in the falls to 2021 tells how long a strategy is and what it pays in costs; none of it protects (checker, part 33): the link with the later falls is +0.78 (0.15) as it is, +0.01 (0.20) with one fixed link to the market taken out, +0.70 (0.11) with what was held each day taken out, mostly costs (+0.42 (0.17) before them); the best fifth to 2021 loses 3.0 points (1.1) a stretch since, all of them 4.0 (1.0). The group so chosen to 2021 (59) loses 3.0 points a stretch since 2022. So there is no protection to add to the live portfolio from what we have.

85. **What a strategy earned for its swing says something about what it earns next; "confirmed" does not, and in raw money the link is absent in the hard years** (`fast/twins_step5/later/RUN.md`, last part; checker C, blind, own code: HOLDS, `fast/checkerc/LATER.md`). 100 plans drawn at random among the 1,705 books without a common record, refused ones in, and the 250 recorded, weighted to stand for every book ever judged; measured to the end of 2021 against net Sharpe from 2022 to August 2026, our costs; six measures, one reading, marks written before. Rank links: past Sharpe +0.59 (0.22), on the line of what was asked (2.6 errors); t in its forms +0.15 to +0.24 (0.10), hinted at best. Books "confirmed" at the end of 2021 earn no more after: -0.29 of Sharpe (0.29). Drawn books by third of past Sharpe: later -0.49, 0.06, 0.40. **By year the raw link is -0.37, +0.66, +0.61, 0.00, +0.09 (2022 to 2026): the market carries it. With the market taken out of the later days it is +0.58 (0.10), above 0 in all five years (0.37, 0.38, 0.38, 0.22, 0.18)**; measured afterwards, an explanation, not a rule one could have traded. A lead, narrowed the same day: the t may say something only on ideas that came from a brief (0.90 (0.09), but 14 books); not on patterns seen in a record (0.35 (0.29), 31) nor on children (0.06 (0.11), 291). These two were born on the same years they are judged on: their mean t to 2021 is 1.5 to 1.8, the briefs' 0.05. 80 ideas from 80 briefs: finding 92. With no skill at all, the real market shares and months kept, the past Sharpe's link would be 0.12 in the middle and as high as the real one 3 times in 5,000. Cannot be removed: the ideas were written with 2022 to 2026 known; only unseen days can tell, so this is no proof that choosing by past Sharpe works from now on. No rule is changed. Is it money: finding 86.

86. **Choosing by past Sharpe lasts, but it has not paid in the hard years** (`fast/lasting/RUN.md`; the 86 drawn plans and the 250 recorded, weighted, end of each year against the next one; marks committed before; not checked). Link with the next year, 2020 to 2026: +0.62, +0.62, -0.37, +0.64, +0.61, +0.03, +0.14; mean +0.33 (0.08): the four +0.6 are the four years of rise. Top third +6.2 bps a day (2.4) over 2020-26, **-3.3 (2.2) in 2022, 2025 and 2026, under 0 in each** (bottom third -2.9 (1.9)): the mark is missed. The t adds nothing once the past Sharpe is known (+0.05 (0.09)). At the end of 2021 the books that paid earn more after than those that did not (+0.54 of Sharpe (0.20)); "confirmed" does not tell them apart (-0.29 (0.28)); whether it closes the door on good books is not told (4 books on one side; settling it would take about 930 plans, 270 machine-hours: not advised). With the market out, seen after, the link is +0.31 (0.05) and above 0 in all seven years, but in the hard years it is the bottom third that loses more, not the top that earns. **The choice and a hedge together** (question 5, one form, marks first): top third by past Sharpe less its market part, hedged in BTC and ETH: hard years +1.9 points a year (3.2), nothing shown; 2020-26 +8.5 (2.7). The hedge adds nothing (-1.4 a year (0.8)); the choice does (+5.6 (1.6) over all books, +4.1 (2.0) in the hard years): it leaves out losers, it finds no earner there. Closed. Next: finding 87.

87. **Among all the ideas we ever judged, few more earn in 2022 and in 2025-26 than chance gives, and nothing holds them together** (`fast/hard_years/RUN.md`, marks before the count; not checked). Net of our costs 24 of 100 earn in both (the 86 drawn, weighted), chance with the same market shares, costs and months gives 13, above 23.2 one draw in 40: met by a hair; before costs 31 against 21, not met. The best ones are not better than the best of chance. What a book earned in 2022 says nothing of 2025-26 (+0.02 (0.18), market out). In the good years the method does see it: 63 against 42. Of 14 traits none helps in both samples; reading volume, buying what fell and a high past Sharpe go with fewer earners. **What was never tried: of 2,160 plans 2,116 read the price of the coin itself** (trend 1,048, reversal 837); 3 compare coins with each other; none reads derivatives, on-chain, news, carry, value, volatility itself, events, or learns. The study tried most of these outside the workflow, nothing kept. Two holes are left by the files: the use of a coin's own chain, and its price against what its holders paid (finding 88).

88. **The three gaps left do not meet their mark either** (`fast/holes/RUN.md`; marks and program committed before the data were fetched, side chosen to 2021, one reading each; net of our costs, market out, bps a day, hard years then 2022-26). How much a coin's chain is used (16 coins): +1.5 (2.6), -1.2 (2.3): closed. Its price against what holders paid, low bought (15 coins): +1.6 (2.5), +2.5 (2.3); to 2021 +5.5 (5.1): above 0 in all three, 1.1 errors at best, not told from luck, about 15 years to tell; the site rebuilds its history. Months as a horizon (12 months less one, held 3): -2.5 (3.4), -3.8 (2.6): closed. Only a Sharpe near 1.5 could have passed: "no" means not large, not nothing.

89. **The bot and its opposite held together: +0.14 of Sharpe over 2018-26 (error 0.10), 0.2 asked; with a rule that steps aside in seasons of small coins +0.08 (0.08): both miss, CLOSED** (dig 19, `fast/opposites/RUN.md`; asked by the design session; 2 variants, marks before, the checker's points written in before the run; checker, own lists, prices and marks: the miss HOLDS on both lists, also with no cost at all, part 38). Opposite = bitcoin held, the 60 most traded sold, set again each day, a quarter of the risk, each leg sized on its own past. The bot 1.83 to 1.97; 2018-21 -0.10 (0.21), 2021 alone -0.63; 2022-26 +0.31 (0.13), on the years and the list where the opposite was found; places 101 to 160 +0.09 (0.14). **One coin:** set again each day the ruin is gone (RAVE 9.6 % of the account for 138 at one part in 60), but a jump inside a day still takes 20 (UNFI); 3 % asks for one part in about 400. **2021 is many coins rising together, not one:** no share per coin cures it. **What it costs to hold (part 3):** funding -1.5 points a year for 1 sold, and paid by the seller in the bad years (2022 -5.6, 2025 -9.5, 2026 -11.7); 250 USD cost 9.1 bps; Kraken lists 30 of 100 of the 60 most traded in 2022, 72 in 2026, and 6 to 36 of places 101 to 160: that list could not be sold there. In the pair the sold side is only 4 to 15 % of the account, so one coin of 60 takes 0.8 to 3 % of it at worst (UNFI): near the mark. **The rule (part 4): out while the average sold coin has beaten bitcoin over 90 days.** The 60 most traded +0.08 (0.08) over all, +0.14 (0.12) in 2022-26; places 101 to 160 -0.07 (0.09), -0.05 (0.11); worst fall and 3 % a coin met. Since 2022 it gives -0.17 (0.05) against the plain pair, and calendars drawn at random -0.15: the lead of the small coins does not say when to stand aside, any dates would have done as well; the cost is being out of a book that paid. No coin took over 2 % of the account in these years; one like UNFI on a bad day would pass 3 % on the second list. Seen, not proven: since 2022, on the most traded coins, the plain opposite lifts the bot by +0.31 (0.13), by +0.26 (0.13) on Kraken's: it was found on those years, only days nobody has read can tell. **A fault found and mended:** five exchanges of tokens read as price jumps in the daily files of `later/` (COCOS, DREP, BTCST, SUN on spot in 2021, BNX on perpetuals in February 2023); the engine's own files have none. All programs that read them were gone through (`later/RUN.md`, last part): no conclusion changes. A second fault, found from the checker's missing month: Binance's monthly files lack 26 to 28 February and 1 and 2 April 2022 for 47 perpetuals (its daily files have them; the engine's files were already mended). Both mended, this finding becomes +0.09 (0.08) and +0.15 (0.12) on the 60, -0.08 and -0.07 on places 101 to 160; the plain pair +0.14 (0.11), since 2022 +0.30 (0.13), and +0.06 (0.15) on places 101 to 160; F5's 2022 is 35 % for 41.

90. **There was nearly as much to win in the hard years; what is missing is a forecast strong enough at a day or a week** (`fast/prize/RUN.md`, a map, no signal searched; definitions before the figures; not checked). Always right, after our cost: 330 bps a day in 2022, 2025 and 2026 against 371 in the good years. Link between forecast and move needed to pay the cost, then for a Sharpe of 1, one who always bets: an hour 0.122, 0.130; 4 hours 0.063, 0.077; **a day 0.026, 0.061; a week 0.010, 0.099**. What we have had in the hard years: the bot 0.042 at a day (0.046 in the good ones), the only one over its line; learning at 4 hours 0.016 (0.070); the 106 effects 0.002. Coin against coin, no signal ever paid at a day or under. A daily link of 0.055 would show at 5 errors on the hard years alone: a daily idea that does not show there is not there. (A first sign, that the bot's being right had not shrunk, was broken the same hour: finding 91.)

91. **The bot has been right less often since 2025, and what stopped paying is being in the market on the right DAYS, not the choice of coins** (`fast/prize/WHY.md`; checker, own drift and code: the figures HOLD, the reading is his, part 36; 25 research coins, spot, our cost, no funding). Bps a dollar held a day, market out by links known at the date, good years then 2022, 2025 and 2026: **market timing v8 36 (9) then -13 (7), replay 39 (11) then 8 (9); coin choice v8 9 (4) then 9 (3), replay 5 (3) then 5 (3).** Being long on the days the market rises was four fifths of the money. It is the longs in both periods; v8's shorts did not fall; all its 15 strategies are lower, 3 make half. **How much is more than bad luck cannot be told from nine years:** with a constant skill the three lowest of nine years show a gap of 32 (16 to 49) for v8, whose own is 49 (as large 5 times in 100); replay 35, 44 times in 100. The last 20 months against all before: as large by luck 0.5 and 1.6 times in 100, but a stretch as low somewhere in such a history 16 and 40 times in 100. A hedge repairs nothing (findings 46, 86): it takes away the days with the market. Facts A1 and B33 stand.

92. **On ideas written before looking at results our t ranks what follows, by a hair, and finds no winner; ideas grown from others keep two thirds of their strength, but held together they are the bot over again** (`fast/twins_step5/later/RUN.md`, "The second draw" and after; checker C, blind: HOLDS WITH CHANGES, `checkerc/SECOND.md`; marks before). 80 ideas from 80 of our 84 briefs, refused ones in, 61 readable: link of the t to the end of 2021 with the net Sharpe from 2022: 0.35 (0.13), 2.7 errors for 2.6 asked; 0.41 with cost and side out; 2.0 errors when the luck of the months is drawn too. The plan's own t 0.11 (0.13); past Sharpe 0.74 (0.20). **Not money:** the highest third by t earns +0.28 of Sharpe before cost, -0.24 after; all of them -0.37. **The level** (t a root of a year, to 2021 then after): briefs 0.04, 0.03; children 0.54, 0.36 (0.12); patterns seen in a record 0.71, 0.51 (0.22, 10 books). Looked at after, not checked: those whose choice saw the least of 2022 on keep 0.34 (0.09), net +0.26 each, 20 of 24 above 0. **Held together from 2022, refused ones in (checker, blind, own code: HOLDS, part 39):** the grown ones 0.03 to 0.20 of Sharpe (0.5 to 0.6), linked at 0.76 with the replay, -1.2 to -1.7 left without it; those that saw the least 0.85 to 0.94 (0.4), without the replay -0.21 to +0.27 (0.4), not told from 0; a quarter of them beside the bot -0.09 (0.14). The briefs -3.65. Not a cost: before any cost nothing is left either. So growing an idea finds more of the bet we hold; a better way of searching is not shown. **Do children only inherit parents chosen on all years? It is neither shown nor excluded** (43 parents made; checker C, own code: HOLDS, `checkerc/PARENTS.md`; errors with the luck of the months): after 2021 children 0.38 (0.15), parents 0.33, no better than their children (-0.05 (0.11)); children of the 18 with a parent at or under 0: 0.27 (0.21); at most a quarter of the level could come through the parent, up to six tenths with two errors. **What matters more is the years: the children's strength is 2023 and 2024** (by year from 2022: -0.05, +0.90, +0.78, +0.11, +0.07 (0.20)): in the hard years there is none, before any cost.

93. **What funding earns by itself, with no bet on the price, is no more than a dollar's own interest in the hard years: CLOSED before any cost** (dig 20, `fast/carry/RUN.md`, asked by the design session; mark before; checker B counted it apart: the same, `checker_b/carry_check/TRAPS.md`). Bitcoin and ether held on spot, half each, their perpetuals sold; funding received less the US 3-month bill, % a year, 2020 to 2026: +21.9, +34.0, **+0.4**, +2.9, +7.3, **+0.9**, **-1.6**; +2 was asked in 2022, 2025 and 2026. On Kraken's own rates, from its public export since March 2022: **-10.2** in 2022 from April (rows read per hour, as its older contract shows), +4.0, +10.8, **+1.6**, **-1.4**: the seller paid there in 2022. **On the bot (`carry/KRAKEN_FUNDING.md`; checker B, own code: HOLDS, `checker_b/live_funding/`):** before December 2025 our results charge Binance's funding for Kraken's; with Kraken's own, finding 74's v8 goes from +23.8 to +23.5 % a year (2025-26 -1.5 to -1.3), v28 from +34.0 to +33.8 (+7.4 to +7.7), the replay's Sharpe stays 1.77. Worth knowing beside: steps 5 and 6, `combine` and the final tests charge NO funding (about 1.5 points a year of v8 at live size, 1.2 of v28). By Kraken's European rules the coins could be the margin (99 % of BTC and ETH count, 10 % to open, 5 % to keep), but a loss not covered by dollars costs 21.9 % a year, and the live bot would trade the short leg away. **Idle dollars:** at its worst the bot asks 22 % of the account as margin; the rest earns nothing there; at 2026's bill it is worth at most 20 USD a year on 540 and 370 on 10,000 kept elsewhere, less what must stay to bear a fall: a matter for a larger account.

94. **Large US stocks do not give many more separate bets than coins, and an account of this size could not hold them: CLOSED at parts 1 and 2** (dig 21, `fast/breadth/`, asked by the design session; definition, stop rule and expected figures before; the estimator proven on made-up days; the checker's ten points reached the author after the count: those that could move it were run after, stocks over our coins stay at 2.3 to 4.8; the count of the 100 coins rebuilt by the checker on its own data: HOLDS, part 41; the stocks' not). Truly separate bets a day, middle of 2018 to 2026, common move out: our 24 coins 18, the 100 most traded 58, 500 stocks 47, 26 funds 10; common move in: 2.2, 3.1, 11.4, 6.3. Stocks over our coins 2.9 and 4.6; 5 was asked. **So coins against each other already offer 18 to 58 bets a day; what lacks is a forecast there:** 0.064 of link is needed at a day for a Sharpe of 1 (0.042 with 100 coins), and nothing we had passed 0.012 (finding 90). For stocks 0.028 at 2,500 USD an order, 0.101 at 250: cost at large orders makes them easier, not their number. **Facts of access** (`breadth/FACTS_DATA_COST.md`, pages read): 15 bps one way at 250 USD, whole shares only by program; 10,000 USD hold about 20 lines at 2 % a year if changed monthly; no free prices of single stocks with the companies gone, but French's library holds them as portfolios. Kraken lists 28 stock, fund and index contracts for Europe: 20 companies. Part 3 (published effects) not run, as the stop rule says.

**On the record (25 December, 09:55):** to check test 3 the checker opened v28's `path_to_live.json`, which also holds the summary of its final test on days after 2026-08-31; it saw the summary lines, uses none of them, and no result here depends on them.

**On the record (25 December, 08:57):** while comparing with committed records, the events session's search was too wide and printed 4 window results of the four final coins (strategies 092-01 4h and 026-04 1h, windows w16 and w18, 2021). Used for nothing; the search was narrowed. Committed files, no price read.

## What these findings cover, and what they do not
They measure **the strategies found so far**: simple price patterns, mostly daily, on 25 coins. Looked at only a little: decisions within the day (9 simple hourly rules). **Not looked at: the same patterns at smaller scales, machine learning, the crowd's emotions and mental shortcuts, pattern recognition and popular trading beliefs, strategies built on limit orders.** So they say what today's bot can earn, not what is reachable. The second wave (the operator, 2026-12-23, 23:30 Paris) looks there.

## Running
- The second wave, ten directions: rules, bar and boundaries in `study_1m/fast/BRIEFS.md`; judged by one tool, `study_1m/fast/fast.py`.
- The order books are sampled every 30 minutes (`sample_depth.py`).

## The second wave, what is known (kept up to date; each direction's `RUN.md` on its branch has the detail; all to 2021)
| Direction | Variants | Found so far | Not looked at, next |
|---|---|---|---|
| 1. scales | 194 and more | No candidate (bar t 3.6). A price is NOT alike at every scale (1 cell of 9; 7 asked): moves under about 4 hours partly come back, moves of 16 hours and more go on. Held patterns scaled down: nothing pays at 15 min; at 1 h only falls bought back, a bounce of thin trades; 4 h and 1 d prove nothing (confirmed on all years). Nearest miss: a coin's own 16-hour move followed 16 hours (t 4.2 on ours, 0.2 on 50 others, 4.0 on the 25 most traded at the time; failed 1 of its 4 checks). Large moves can be forecast (45 of the 100 largest at 4 h, chance 20). Patterns with their HOURS kept carry over to other clocks, bars do not; "first up day in a fall, sold" (held most by the replay) hangs on midnight. A large 4-hour rise followed 16 hours is the market's rise, not the coin's. **Our 25 coins flatter the years to 2021** (rule 17) **The size expected does not say which of the bot's trades to take:** 2 variants, t of the difference 0.1 and -1.4 | done: the bot's own strategies are not flattered to 2021 (finding 41), new ideas chosen on our coins are |
| 2. learning | 23 | **Candidate, the strongest; HOLDS to 2021 for checkers B and C:** boosted trees, 40 price and volume signals, all coins together, the next 4 hours, decided every hour. To 2021, after costs, filled at the average price of Binance's first minute: Sharpe 3.68 (t 7.1); at Kraken's first trade AFTER the signal 3.25 (t 6.3); one hour late 2.65 to 2.81. Checker B's own rebuild on closes: 3.39. Signals from Kraken's own hours do as well: no other data source needed. Weak point: the cost (15 bps a side 2.00 to 2.30, 20 bps 0.85 to 1.02; filled in minute 5 at 20 bps 0.26); much of it is one bet on all coins. **Passes rule 17:** taught and traded on the 25 most traded of each day, dead ones in: Sharpe 4.82, 2.79 one hour late; taught on ours, traded only on coins it never saw: 4.48, 3.08. **Kept to coins with a perpetual open at that hour (the doubt that broke twins), 2020 and 2021: 5.14, 2.18 one hour late** (5.06 and 2.25 without the condition); 2018 and 2019 cannot be judged on this. **Checker C: HOLDS on that doubt** (own count 5.12, 2.14 late; all 100 coins on dollar pairs). Its weak side, 2020 and 2021: the shorts (Sharpe 2.07, 0.33 when an hour late, against 5.09 and 2.49 for the longs); about 29 bps a side breaks it even. 64 of 100 trades wait for a return, 72 % of the gain. Its own forecast ranks its trades: the smallest expected gains still pay. A version that trades 39 % less (stays until the gain the other way passes the cost) does better, above all at high cost (20 bps a side: 2.3 to 2.4 against 0.9 to 1.0): found after the results, so NOT the one read; for a live version. Linear models and 24 hours fail. 2022 on NOT read **17 of 17 neighbouring settings pass** (Sharpe 2.8 to 3.9) The others' signals (115) add nothing to it: 4 sets, none by the 0.3 asked; the state of a coin and dated events together +0.26 and +0.28 over 4 seeds: just under, a lead for a later version. To run it: under 0.1 s an hour, retrained every 3 months in 23 s **Checker B: HOLDS on all six doubts** (own rebuild 3.93; author's positions at the first minute 3.70, Kraken's first trade after 3.08; no leak; 12 plain rules at best 0.89; 171 coins never taught 4.36). Its limits: mostly ONE bet on all coins (that alone 2.53; what each coin adds earns less than its cost); at 20 bps 1.0 or less; worst fall 45 % at full size; two thirds of the gain in 2 hours. **Its one reading granted 2026-12-24 01:15** (final.py, commit 814794cbc56) | the reading's result; the real cost of the first minute on Kraken |
| 3. crowd | 39 | **The panic rule is withdrawn by its author: it fails rule 17.** On our 25 coins t 3.33, Sharpe 1.67; on the 25 most traded at the time Sharpe 1.20, and -0.13 when 15 minutes late (above 0 asked): the return after a panic exists, but is gone within 15 minutes on coins one could have picked. Its reading of 2022 on is not spent. A coin has no habit after a shock (3,925 cases, correlation 0) Forced closures and open positions, to 2024: 4 rules, none passes (best t 1.13, bar 2.9). **Its report on them (branch study-1m-crowd-20261223, commit 56f53005e32) describes prices of 2022 to 2024: NOT merged here, and directions 5 and 8 do not read it before their own final readings** Its signals as a condition for the bot's bets: 3 tried, all make it worse or the same News, a trial on 8 months of 2018 to 2021 (199 days): the TONE of the news says nothing (t 0.0 and -0.1); how much the news talk of crypto, a little (t 1.71 on the next 24 h; one of six measures reaches 1.5 by luck 1 time in 3)  **News: closed, no.** Press attention and five other measures, tried on 8 months then on 40 months never read: t 1.43 (2.5 asked), 20 bps for a usual change against 19 bps of cost | closed; what traders write themselves is NOT measured: the free archive is down for some weeks (its page of 2026-12-21), to look at again about 2027-01-07 |
| 5. limits | 44 | **READ ONCE ON 2022 TO 2026-08: FAILS, closed** (2026-12-24 01:12; conditions written before). A purchase waiting 4 usual hourly moves under the price. Strict fill, Sharpe: Binance -0.24 (0.5 asked), Kraken's mark price -0.82 (0.5 asked), one hour late -0.66 and -0.76 (above 0 asked); only Kraken's own trades a tick beyond are above 0 (0.83, late 0.44). To 2021 it had 3.29 / 2.28 and held for two rebuilds: the arithmetic was right, the years were not. Falls still come back (69 of 100) but give 20 bps a fill instead of 92, and 59 fills of 100 now come with 10 coins or more falling together. The hourly reversal, panic x waiting orders, and direction 2's trades entered by waiting orders (4 variants, 0 pass): fail. **What candles cannot say: whether an order AT the best price is filled** | a live record of Kraken's public trades and best prices, paper orders only: fills and costs, for the bot too |
| 4. patterns | 175 | **Closed: none of 34 beliefs kept** (bar t 3.6; plain table for the operator: `patterns/FOR_THE_OPERATOR.md`). Moon, weekend gaps, Fibonacci, double tops, head and shoulders, RSI, Bollinger, supports: nothing. Golden cross and breakouts at 4 h: the bot's own trend. Turn of the month: passed, then failed its checks. Shapes found by the machine are real but worth 9 to 13 bps a dollar traded against 9.5 paid; 308 coins of past instead of 25 change nothing Coin against coin by shapes, entered by waiting orders: fails (3 variants; t 4.45 on the kind fill, -4.50 on the strict one): the orders missed would have made 58 to 126 bps, the filled ones lose | - |
| 6. events | 32 | **Closed: nothing passes.** To 2021 the falls after a delisting (29 % in 24 h) and a new listing were real but could not be sold short. Where a perpetual exists (2022 to 2024): delisting +690 bps after costs but 13 cases, t 1.1; the fall is now half gone in one minute; one squeeze to 3.9 times the entry price; six bets, best t 1.42 (2.5 asked). Friday: some day looks as good in 200 of 2,000 shuffles. Central bank, inflation, jobs, upgrades, maintenance: nothing. 2025 on not read | - |
| 7. premium | 87 | **US buyers: BROKEN by the checker, narrowly; no reading.** No error in it, but not shown to be more than a rising market: beyond the market t 1.90 (2 asked), holding every coin the same days gives t 3.65, and it hangs on how empty hours are counted. Kept as one signal for direction 2. The gap or funding: no help to choose the bot's bets, nor to forecast the size of moves. **Crossing 8, a measure:** sharp falls bought when the perpetual is CHEAPER than spot gain 323 bps against 140 otherwise (difference 182, 5 to 95 of 100: 53 to 310; 2020 and 2021; nothing in 2019 on another venue) On direction 5's fills the gap adds nothing once the order's distance is the same: not an improvement | - |
| 8. size | 117 | **Falls in agitation: holds for the checker as a rebuild, misses the bar on the coins of the time** (t 3.17 to 3.23, 3.6 asked); same bet as direction 5's; no reading. **What the state of a coin says (corrected 2026-12-24 00:50): only what follows a FALL.** After a fall in calm it goes on (-58 bps in 24 h beside the average day), in agitation it comes back (+105); after a rise, nothing. Standing aside in agitation helps no follow rule on the coins of the time (4 tried; the gain seen on direction 4's rules was our 25 on Kraken). **The bot earns 59 % of its gain on the 28 % of its money held in agitated coins, about nothing in calm:** nothing to drop; a new bet that lives on those days adds less than its Sharpe says. Leaving direction 2's bets sooner: worse Falls that go on in calm, sold short: fails (t 1.05) **After direction 5's failed reading its own reading is not spent: the same bet, flattered by the same days** | closed; it runs the combination after the readings |
| 9. twins | 101 | The published pairs rule fails; following the coin that left fails. **The first-hour bet: BROKEN by checker C for a bot that trades perpetuals; no reading.** A coin far from the others comes back a little within the hour (t 7.7 in the checker's own rebuild), but 31 % of its bets are on coins that had no dollar pair then, and 62 % of its shorts on coins nobody could sell; on coins with a perpetual at that date t 2.71 (bar 3.6), 0.46 when 15 minutes late. "Twins" is not the reason either: 5 coins at random do as well. Its author checked and agrees (t 2.07 with a perpetual). **Any rule that sells short can be judged only from 2020 on the 25 most traded coins, from 2021 on the 50** (no perpetuals before) | closed |
| 10. exits | 67 | No candidate (bar t 3.3). **The bot's exits are not its problem:** 11 others tried on its own trades and on 720 ideas (149 not confirmed): cutting a trade sooner hurts (t -2.7 to -3.3), holding it longer changes nothing, no failed idea is saved by its exit. Turtle: t 2.6 at 1 day and 4 h, adds nothing. Why stops hurt: after a fall of 1 usual daily range the next hour gives +74 bps Entering later does not help either (4 rules, t -0.4 to 0.9): the bot's best entries come after a move AGAINST it (+129 bps in 24 h) and it takes them at once | direction 5's candidate: many fills together in a crash |
| 14. positions (2022-24) | 25 | **CLOSED, no candidate, no reading.** (25 December: a mended hole of the price files brought coins against coins to t 2.93 for 2.9; rebuilt by checker B: 2.82 in its committed form, 2.52 to 2.65 with every trade paid; closed for good.) Against the crowd, and with the large accounts against all: Sharpe 1.69 and 1.94 (t 2.93, 3.36), also on the coins of the time (1.95, 1.72), but nothing left while the price is in an ordinary state (test written before). Coins against coins, money equal on both sides: 4 more, best t 2.65 of 2.9 asked. **Even so they earn only in months when coins rose** (crowd over 120 hours: +3.57 % a month, against -0.18 % in the 20 months of 36 when coins fell). Open contracts, options' swing: little. That these figures can be had live is not shown | 5 variants left unspent, on its own advice |
| 20. insurance (2021-24) | 4 | **CLOSED, no candidate.** On paper people overpay for protection (BTC: 65 % of swing expected, 57 % came; the seller paid 69 months of 100, 10 of the bot's 11 losing months). At the prices really offered nothing is left: -0.14 to -0.72 % a month on 12 to 13 real months, -0.02 to -0.67 estimated on 45; worst month -11 %; the bot's Sharpe 2.36 becomes 1.77 to 2.27. The overpaid part is the protection against ruin | selling the far options alone (the overpaid part AND the ruin); 42 days of quotes missing, a free source's limit, not gone round |
| 15. recent (2022-24) | 433 | **None of the simple families works in 2022-24:** best t 2.59 (3.9 asked; with the days shuffled, luck alone reaches 3.04 in 5 of 100). See finding 38 | then the 106 old effects held together: 4 versions, none passes (finding 39). Closed |
| 16. filter (2022-24) | 6 | **CLOSED, none passes the mark fixed before.** A model given all that is known at a bet's start sizes the bot's own bets: +0.19 of Sharpe at best (+0.2 asked, and worse than the bot in two years of three), the five others -0.08 to +0.02. It finds the days when bets are LARGER (gain and swing up together), not the bets that are better: among bets of the same day the link is 0.026 at most. The mark was fair: a skill of 0.05 would pass 93 times in 100, no skill 3 | 2 variants left unspent, on its own advice |

**One thing seen from four sides (2026-12-24, 00:30 Paris; days to 2021): sharp falls in agitated markets come back in part, rises do not.** Directions 3 (panic), 5 (orders waiting under the price), 8 (falls in agitation), and 10 (why stops hurt). They are ONE bet, not four: only the best version went to a final reading, **and it failed (2022 to 2026-08): a fall still comes back, but by about a fifth of what it did.** Its danger is the same everywhere: the coins that never came back, the cost in a panic.

**Are the candidates different bets?** (`fast/candidates_beside.py`, 2018-09 to 2021; every one was chosen on these days: a CEILING, not a result.)
| | Link with the bot (days) | On the bot's 20 worst days | Sharpe, half the risk to it (the bot alone 2.62) | A day at a 20 % fall (the bot alone 0.205 %) |
|---|---|---|---|---|
| 2. learning | 0.14 | 0.0 usual days | 4.59 | 0.52 % |
| 5. limits (a tick) | 0.23 | -0.9 | 3.11 | 0.19 % |
| 7. US buyers | 0.33 | -0.3 | 2.51 | 0.19 % |
| 8. falls in agitation | 0.38 | -1.5 | 2.16 | 0.10 % |

**The checker on this table: right as arithmetic, too kind to quote alone.** At 20 bps a side learning takes the mix UNDER the bot (2.25); twins on the bot's own 25 coins 2.52; and the bot's 2.62 here is 1.77 from 2022. **What to quote: from 1.8 to about 2.4 if half of learning survives.** (Twins was broken after this table.)

Between them the links are 0.4 at most (8 with 5; 5 with 7); 2 and 9 hardly touch the others (0.15 at most). Together, equal parts: no better than the bot with 2 alone.

**How survivors are combined: `fast/size/mix.py` at commit 0a49a39778d; settled 2026-12-24 01:03, no reading's result known.** Equal parts of the risk by each one's own past swing, the bot counting for two, 1.3 % of the account a day together; never more than the account's money, each bet's room kept APART, counted on the most it ever needed. **A bet enters if, by this rule, from 2022 the Sharpe gains 0.2 or more over the bot alone AND at least as much is gained a day.** (A second version, 1.4 %, was made without twins and put back: 0.002 % a day of difference.)
| To 2021, each new bet keeping HALF its gain, learning at 15 bps | Sharpe | A day at a 20 % fall | A day as the rule runs, without borrowing |
|---|---|---|---|
| the bot | 2.62 | 0.205 % | 0.144 % |
| bot + learning | 2.84 | 0.238 % | 0.158 % |
| bot + limits | 2.77 | 0.189 % | 0.095 % |
| bot + learning + limits | 2.98 | 0.227 % | 0.105 % |

**Money is the limit, not risk.** Limits keeps 67 % of the account ready and uses 0.4 % on average. Sharing the room with the bot instead (the orders get what its positions leave free): 0.165 % a day against the bot's 0.144, Sharpe 3.09 against 2.97, orders cut on 8 days of 100. That is SHOWN beside the final run and decides nothing: if it is wanted, it is a new rule with its own test. The best mix is 12 % of the way to 2 % a day at half gains, 15 % with learning at 9.5 bps, 22 % at whole gains.

**The two readings of 2022-01 to 2026-08 (each made once, conditions written before)**
| Candidate | To 2021 | From 2022 | Verdict |
|---|---|---|---|
| Waiting orders (5) | Sharpe 2.28 on the strict fill | -0.24 on Binance, -0.82 on Kraken's mark | **fails**, 4 conditions of 6 not met |
| Learning (2) | 3.03 on Kraken, 3.82 on Binance | **1.13 on Kraken's mark (t 2.4), 1.16 on Binance; one hour late 0.47 and 0.36** | **passes, weakly**; checker B's recount under way |

**The frozen mix, run once: NOT KEPT** (`size/mix_beside.py`, rule 0a49a39778d, commit bb50b9e8798). Bot + learning: Sharpe 1.86 against 1.77 (+0.09; 0.2 asked), 0.0755 % a day against 0.0696 %; but a deeper fall, so at the same 20 % fall it earns LESS (0.113 against 0.120 % a day). It helped in 2023 and 2024, and took away in 2022, 2025 and 2026, the bot's weak years. At 12 bps a side 1.72, at 15 1.54. The difference is uncertain: between -0.13 and +0.33 in 90 draws of 100.

Learning, plainly: 2022 -0.24, 2023 2.29, 2024 3.48, 2025 0.37, 2026 -0.61 (mark); from 2025 0.12. At 12 bps a side 0.69, at 15 0.16, at 20 -0.73. At Kraken's first trade after the signal 0.46. Without its 20 best days of 1,624: -0.09. Worst fall 42 % at full size; alone 0.049 % a day at a 20 % fall, 2.5 % of the way to 2 %. Link with the bot 0.32 (0.14 to 2021). **Not worth money today: the real cost of the first minute on Kraken must be known, then days nobody has read.**

**The distance to 2 % a day** (the operator's compass; compounded gain a day, sizes chosen knowing these days: flattering). Only what survives the checker enters.
| | At a 20 % worst fall | Share of 2 % | At the size that grows most (its worst fall) |
|---|---|---|---|
| Today's bot, 2022 to 2026-08 | +0.12 % | 6 % | +0.44 % (89 %) |
| Today's bot, from 2025 | +0.04 % | 2 % | +0.06 % (50 %) |
| 2. learning alone, 2022-03 to 2026-08 (passed weakly) | +0.05 % | 2.5 % | +0.18 % (87 %) |

Crossings of the directions, written before being measured: `study_1m/fast/CROSSINGS.md`.

Set aside: a pre-trained price model (Kronos): its training years very likely contain ours, almost no day is left to judge it. How much to bet: half of the size that grows fastest is the ceiling to use in the final report.

## Step back, 2026-12-24 01:40 Paris (after the two readings and the mix)
**What the night shows.** About 870 variants, ten directions, five candidates, two readings, one weak pass, nothing kept.
| Lesson | Evidence |
|---|---|
| **The years to 2021 flatter every idea, by three to five times** | waiting orders 92 bps a fill to 19; learning Sharpe 3.0 to 1.1; coin against coin 1.16 to -0.16; the bot itself 2.6 to 1.8, then 0.7 from 2025 |
| Effects seen in prices of one market fade together | 2025 and 2026 are weak for the bot (0.99, 0.09) AND for learning (0.37, -0.61) |
| The cost decides at every fast scale | under 4 hours the gain is 5 to 28 bps a dollar traded, against 9.5 paid |
| The checks work | 3 of 5 candidates were stopped before their reading, each for a different reason |

**Which aspects were measured, which not**
| Aspect | State |
|---|---|
| Patterns in the prices and volumes of 25 to 400 coins, 15 min to 1 day | measured widely |
| Crowd, attention, events, funding, gap to spot | measured, nothing; news: nothing |
| Exits, entries, choice of the bot's bets, sizes | measured, nothing |
| **The years on which ideas are chosen** | NOT questioned until now: 2016 to 2021 no longer look like today. To be asked: may new ideas be chosen on 2022 to 2024 and read once on 2025 to 2026-08? |
| **What is special to our venue: Kraken Futures' prices behind the others'** | NOT looked at. Its last trades lag (2022: no trade in most minutes); learning gives 1.13 at the mark and 0.46 at the first trade. Direction 11 |
| The real cost and the real fill on Kraken | being recorded (directions 5 and 10) |

## An exception to data_use.md, for this study only (2026-12-24 01:40 Paris)
Given by the design session on the autonomy the operator gave for the night; the operator is told in the morning and may take it back. `common/data_use.md` is unchanged.
**New ideas may be chosen on 2022-01-01 to 2024-12-31 and read ONCE on 2025-01-01 to 2026-08-31.** Conditions:
1. New ideas only: not the 28-day ranking, the waiting orders, this learning model, nor a close variant (their results by year are known; a changed one is judged only on days nobody has seen).
2. The result to 2021 is shown where the data exists; an idea that clearly loses there says why the market changed.
3. A higher mark: Sharpe 1.0 or more on both price sources after costs, above 0 one bar late, and above 0 without its 20 best days.
4. All readings of 2025-26 are counted together, and the count stands beside each pass.
5. A pass is a candidate, not a find: it comes with its forward run on paper in words (no order, no key, public prices), its first day, and after how many days it says something.

**How likely the mark is to be passed** (`study_1m/short_reading.py`, random gains, 607 days; written before any such reading):
| True Sharpe | 0 | 0.5 | 1 | 1.5 | 2 | 3 |
|---|---|---|---|---|---|---|
| Sharpe 1.0 or more | 10 % | 26 % | 50 % | 74 % | 90 % | 99 % |
| and above 0 without its 20 best days | 1 % | 5 % | 18 % | 41 % | 68 % | 96 % |

So a pass means something, and **a fail does not say the idea is worth nothing**: a true Sharpe of 1 fails four times in five. Readings of 2025-26 under this exception so far: **0**.

**Fifth wave (07:50 Paris), after the design session's reading of the night: two walls, one source (coins rising) and the cost. Closed: one more price pattern on old years; variants of what is closed.** 25 `falling` (the gain in falling months is the target), the cost for real (patient orders over full days, 23 `venues` with what one may use from France), 26 `record`, 22 `elsewhere`, 27 `savings`.

**Third wave (from 01:40 Paris):** 12 `fade`, why the bot itself earns less each year (no new strategy); 13 `delay`, how each gain fades 1, 5, 15, 60 minutes late; 14 `positions`, who holds what (open interest, long against short, options' expected swing), data that exists only since about 2021; 15 `recent`, the simple families already written, chosen on 2022-24. Sizing the bot's trades by a forecast of the move's size, also suggested, was measured in direction 1 with a simple forecast (2 variants): it does not choose the bot's better trades. 16 `filter` asks it once more generally, with everything known at the bet's start.

## Child sessions (opened from 2026-12-23 23:43 Paris; this session checks and merges them, and archives only these)
| Session | Id | Branch |
|---|---|---|
| 1. scales | session_012maTgXBHH6hYFbzp95STTH | study-1m-scales-20261223 |
| 2. learning | session_012maTgUgDVNa7xV32q9FwNG | study-1m-learning-20261223 |
| 3. crowd | session_012maTgVtL2qcqzxLgd3Vy3k | study-1m-crowd-20261223 |
| 4. patterns | session_012maTgXwogxDCpgUbaZrKJc | study-1m-patterns-20261223 |
| 5. limits | session_012maTgY9WQUhCFSEbXPjDXq | study-1m-limits-20261223 |
| 6. events | session_012maTgXBTT7pxQJo84sJuUt | study-1m-events-20261223 |
| 7. premium | session_012maTgUivTTZEsnnDDSvRT9 | study-1m-premium-20261223 |
| 8. size | session_012maTgYGeGDQHAsMZzBYrv2 | study-1m-size-20261223 |
| 9. twins | session_012maTgXfygdtF4AZuM1BzeQ | study-1m-twins-20261224 |
| 10. exits | session_012maTgVBPv9rigumcEfkYe4 | study-1m-exits-20261224 |
| the checker | session_012maTgWFevxQa85MUmHS56Q | study-1m-checker-20261223 |
| 12. fade | the size session (8) | its branch |
| 13. delay | the twins session (9) | its branch |
| 14. positions | the events session (6) | its branch |
| 15. recent | the patterns session (4) | its branch |
| 25a. falling, the market taken out (done, finding 46) | the patterns session (4) | its branch |
| 25b, c. falling: the pool, the half book (done, finding 48) | the size session (8) | its branch |
| 28. queue: patient orders replayed on past order events (done, finding 50) | the learning session (2) | its branch |
| 29. depth: does the order book say the next hours or days | the premium session (7) | its branch |
| 26. record: what to record from today (done: `fast/record/PROPOSAL.md`; almost nothing, for the operator) | the learning session (2) | its branch |
| 27. savings: money added and time (done, finding 45) | checker C | study-1m-checkerc-20261224 |
| 30. crash: what the worst hours would really have cost (done, finding 52) | the learning session (2) | its branch |
| 22. elsewhere: the bot's own daily strategies on gold, oil, indices, currencies (done, finding 51) | the events session (6) | its branch |
| 23. venues: the same trade on other exchanges (first table: FACTS.md C14) | the twins session (9) | its branch |
| 24. dear: leaving out the dearest coins (done, finding 47) | the premium session (7) | its branch |
| 21. moving: the bot on the 25 coins most traded at each date, 2022-24 (done, finding 43) | the events session (6) | its branch |
| 20. insurance: selling the swing that options expect | the twins session (9) | its branch |
| 19. outlook: the money at the end of 2027 | the size session (8) | its branch |
| 18. spread: the true cost on Kraken by coin and year | the premium session (7) | its branch |
| 17. choose: how should an idea be chosen | the size session (8) | its branch |
| 16. filter | the learning session (2) | its branch |
| checker B (direction 2) | session_012maTgUCEVpcSKpzg5VLf72 | study-1m-checkerb-20261224 |

## Variants tried (every one is counted)
| Lead | Variants | Looked at from 2022 |
|---|---|---|
| 2, 35 coins | 9 | 0 |
| 2, 28-day momentum beside the portfolio | 1 | 0 |
| 2, every Binance pair | 9 | 1 (mom28, once: failed, finding 29) |
| 3, outside information | 14 | 1 |
| Only the coins with a record | 1 (thought of after a result) | 1 |
| Choosing at the paid cost | 1 | 1 |
| Daily strategies at noon, and half and half | 2 | 2 |
| Other markets | 2 (trend; holding all) | 2 |
| Pool cut at random, and by date | 2 sizes x 6 draws, 3 dates (no choice made) | shown |
| Simple hourly rules | 18 (9 rules, 2 ways) | 0 (none passed) |
| 4, maker orders | 6 (3 of hours, 3 of minutes) | an execution measure, no choice of days |
| 4, small trades left out | 3 | 3 (figures shown together) |
| 4, sizing by swing | 2 | 2 |
| Pool hindsight | 1 rule, 1 other bar shown | - |
