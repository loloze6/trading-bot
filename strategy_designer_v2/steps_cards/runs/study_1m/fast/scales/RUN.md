# Direction 1, scales (started 2026-12-23, 23:50 Paris)
Question: do the confirmed daily patterns also exist at 4 h, 1 h and 15 minutes, their lengths kept in bars, and do they pay there? Everything below stops at 2021-12-31.

## State (2026-12-24, second round)
**No final candidate. 2022 on was read for one measure of the bot's known strategies only (sections 13 and 14), on the study session's opening.** The nearest: a coin's own 16-hour move goes on (section 5), t 3.0 to 4.0 for 3.6 asked, closed by its own checks.
| Piece | Answer |
|---|---|
| Does a price behave alike at each scale | no: the clock decides, not the number of bars |
| Which moves will be large | yes, forecast handed over |
| The held patterns, scaled down | they pay at 4 h and 1 d only; at 1 h the falls bought back die one hour late, at 15 min nothing pays |
| Scales together | brings nothing that lasts |
| The same patterns with their HOURS kept, decided every hour | as good as on their usual clock, a little better at best: not a new bet |
| A large 4-hour rise, followed 16 hours | real as a bet on the whole market's rise, which the bot already makes; nothing left against the other coins on new coins |
| Choosing the bot's trades by the size forecast | no gain on the whole bot (section 9) |
| Our 25 coins | flatter single patterns taken alone (section 6): on coins never chosen they earn a quarter to three quarters as much. They do NOT flatter the bot as a whole (section 11) |
| Do the bot's daily strategies hang on the midnight close? | few, and not the same ones in both periods; a rule asking them to earn at noon too brings nothing (A) or costs 0.26 of Sharpe (B) (sections 10, 12 to 14) |

**Variants tried: 200** = 72 cells read before choosing rules + 70 (`patterns.py`) + 24 (`together.py`) + 16 (the checks of OWN16) + 16 (`clocks.py`) + 2 (`wait.py`); **226** for the 4-hour rise, with crowd's 26. Bar: t 3.6.
All figures below are on the judge corrected on 2026-12-24 for sections 3, 7 and 8; sections 4 to 6 were rerun on it: no verdict moved (OWN16 on the 25 of the time 3.96 for 4.02, its blend 2.94 for 3.00, the 50 others 0.13 for 0.24).

## 1. Alike at every scale? No (`fractal.py`; the table: `share/fractal_table.md`)
Asked before: 7 cells of 9 with one sign at the four scales. Found: **1 of 9** (Binance; Kraken, three scales: 6). Read one bar late:
| Next move after a move of the same length | 15 min | 1 h | 4 h | 1 d |
|---|---|---|---|---|
| 1 bar | comes back (t -8.7) | comes back (-3.7) | goes on a little (+1.5) | goes on a little (+0.8) |
| 16 bars | nothing (+1.5) | goes on (+3.0) | goes on (+3.1) | goes on (+2.4) |

- **Moves shorter than about 4 hours come back in part; moves of about 16 hours and more go on.** A pattern of N daily bars has no reason to work on N bars of 15 minutes: scaling down changes its sign.
- The strongest lead: after one large 4-hour bar UP, waiting 4 hours, the next 16 hours give +56, +91, +235 bps (bar of 1 to 2, 2 to 3, 3 or more usual moves; t 4.0, 4.4, 2.6), against 19 paid. Large bars DOWN: nothing. Part is these years' rise. These t are a little high (16-hour moves overlap from one day to the next), more so at 1 d with 4 bars.
- At 15 min the return is certain (t to -13 for a coin against the others) and tiny: 1 to 12 bps, under the 19 of a round trip. For direction 5.

## 2. Which moves will be large? (`share/large_moves.py`; numbers: `large_moves.json`)
Asked before: 35 of the 100 largest fifth found at 4 h on both venues. Found: **44.6 (Binance), 43.2 (Kraken)**; chance is 20. 2018 to 2021:
| Next | Largest found, of 100 | Average move everywhere | In the forecast's largest fifth | Right needed everywhere | There |
|---|---|---|---|---|---|
| 1 h | 47 | 0.86 % | 1.47 % | 61.1 | 56.5 |
| 4 h | 45 | 1.68 % | 2.77 % | 55.7 | 53.4 |
| 24 h | 41 | 4.28 % | 6.53 % | 52.2 | 51.5 |

"Right needed" is the arithmetic of 19 bps a round trip on a bet whose wins and losses have the same size. The last 24 hours' swing alone gives nearly all of it (46, 44, 40); hour and weekday add little.

## 3. The held patterns at four scales (`patterns.py`, all 70 lines in `patterns.md`)
The 10 most held that can be scaled (weekend and weekday ones cannot). **They were confirmed on all years, 2022 on included, so at their own scale a good figure proves nothing.** Before costs, bps a trade; a round trip costs 19:
| | 15 min | 1 h | 4 h | 1 d |
|---|---|---|---|---|
| Wide bar closing low, bought | 2.5 | 22.6 | 45 | 230 |
| Break of the last 6 bars' high on heavy volume, bought | 0.9 | 5.7 | 110 | 496 |
| Heavy up bar in a rise, bought | 2.7 | 26 | 152 | 890 |

- **15 min: none of 20 pays.** 1 h: only the falls bought before a large forecast move, on Kraken spot (t 4.4 and 4.3); on Binance t 2.2 and 1.8, and below zero one hour late (-1.3, -0.5). That is the bounce of thin trades: **not a pass** (`patterns.md` marks them, its test did not ask Binance one bar late).
- 4 h: the breakout (t 5.7; Binance 3.8) and two others pass, one bar late as good. The bot holds two of the kind already: correlation 0.33, +0.09 on its Sharpe.
- Used only before large forecast moves, a trade gains two to four times more, but there are fewer: t moves little.

## 4. Clock, own part, scales together (`together.py`, `together.md`; 24 variants)
- The breakout decided every hour or every 15 minutes with its clock lengths kept: t 5.1 and 2.2, against 5.7 every 4 hours. **Deciding more often adds nothing.**
- 1-hour falls bought only in a 5-day rise, or only in a 5-day fall: under zero one hour late on Binance. Breakouts only in a 60-day rise: no better than all.
- The coin's own part (its move minus the average coin's), followed, no net market: the 12 variants have t 1.9 to 4.2 on Kraken, 1.7 to 3.2 on Binance. The best (OWN16: past 16 h, held 16 h, only moves over 1 usual): t 4.15 and 3.24, as good one hour late, correlation with the bot 0.15, +0.24 and +0.20 on its Sharpe.

## 5. OWN16 on coins it had not seen (`unseen_coins.py`, `at_the_time.py`, `candidate.py`, `blend.py`)
| Coins | t | One hour late | Earned per dollar traded, bps (cost 9.5) |
|---|---|---|---|
| Our 25 (Kraken) | 4.15 | 4.31 | 41 |
| The 50 most traded others: asked 2.0, **fails** | 0.24 | 0.99 | 10.6 |
| The 25 most traded at the time, ours and others (chosen after that failure) | 4.02 | 4.05 | 29.8 |
| The same, its six neighbours held together: asked 3.6, **fails** | 3.00 | 3.07 | 33.1 |

On the 25 of the time it holds without its 10 best days (2.6), without any of its 10 best coins (3.6 at least), and adds 0.34 to the bot's Sharpe. It failed one check of four: 3 of its 6 neighbours reach t 2.5 (4.0, 2.7, 2.6, 2.4, 2.2, 1.7), 4 were asked. **The honest figure is the average, Sharpe about 1.6, not the 2.2 of the peak.** All its gain comes from the coins over the average; those under it earn nothing. In 2019 it earns nothing (0.05).

**It lives on agitated days** (measured by direction 8, not rebuilt here): standing aside in agitation takes it from Sharpe 2.16 to 0.26 on the coins of the time. The bot does the same, so OWN16 is less unlike it than its correlation of 0.22 says.

## 6. Our 25 coins flatter the results to 2021
They were picked as coins still alive and traded in 2026. Per dollar traded, bps, Binance, 2018-08 to 2021:
| Rule | On the 25 most traded of the time: t | Our coins there | The others there | Difference, 5 to 95 of 100 |
|---|---|---|---|---|
| 4 h breakout (the bot holds its kind) | 4.17 | 58 | 38 | -3 to 42 |
| Heavy up bar in a rise | 2.60 | 74 | 47 | -3 to 58 |
| Flat bar after a rise | 2.09 | 61 | 46 | -11 to 38 |
| OWN16 | 4.02 | 46 | 22 | 4 to 45 |

- The gain on the others is always lower; only for OWN16 is the difference beyond luck. Size counts too: on the 50 most traded others the breakout has t 1.96, 25 bps.
- Good for the bot: the breakout stands on a list one could have picked at the time. A caution: **figures to 2021 on our 25 may be too high**, those of every direction and of the bot's replay included. Not measured from 2022.
- Proposed for the five directions: an idea that passes on the 25 is also run on the 25 most traded of the time.

## 7. Hours kept, on every clock (`clocks.py` A, table in `clocks.md`; 12 variants)
Each daily pattern on the 24 days that end at each hour, one 24th of the money on each; the two 4-hour ones on 4 clocks. t, Kraken / Binance:
| Pattern | Usual clock | Every clock | Better by 0.5 on both, as asked |
|---|---|---|---|
| Heavy bar closing low, bought | 2.45 / 2.26 | 3.55 / 2.77 | yes |
| Wide bar closing low, bought | 3.36 / 3.31 | 4.28 / 2.51 | no |
| Flat bar after a rise | 4.52 / 2.86 | 5.26 / 2.90 | no |
| 4 h breakout | 5.69 / 3.84 | 6.43 / 3.88 | no |
| 4 h heavy up bar in a rise | 4.85 / 2.98 | 5.68 / 3.38 | no |
| First up day in a fall, sold | 1.59 / 2.03 | 0.21 / 0.38 | no: it hangs on midnight |

Lengths kept in hours do carry over to any clock, as the scale table predicted; lengths kept in bars do not. Beside the bot they add -0.85 to +0.23: known bets.

## 8. A large 4-hour rise, followed 16 hours (`clocks.py` B, `wait.py`; 4 + 2 variants, 226 with crowd's)
| Rule, coins | Long only: t | Against the average coin: t |
|---|---|---|
| At once: our 25 / the 25 of the time | 3.66 / 3.92 | **-1.13 / 1.91** (2.0 asked on both: fails) |
| After waiting 4 h, both lists (seen before the rule was written: no proof) | 5.72 / 4.33 | 2.60 / 3.35 |
| After waiting 4 h, ranks 26 to 60, never met (asked 2.0 in both) | **3.16** | **0.26: fails** |

- The first 4 hours after a large rise partly come back, so waiting helps: seen on two lists, in line with the scale table. It matters for crossing 5.
- Long only holds on new coins, on the four clocks (3.8 to 5.7) and on 4 of 4 neighbours at double cost. **But it is the rise of the market after a coin has jumped**, not of that coin; on our 25 it adds nothing to the bot (2.65 to 2.64). 3 of its 5 checks fail: not sent.

## 9. Does the size forecast say which of the bot's trades to take? No (`choose_trades.py`; a new question, 2 variants, bar t 2.5)
The replay to 2021, trade by trade (29,054 trades, 77 strategies; the days rebuilt match the replay's: correlation 0.9997, Sharpe 2.97 for 2.95).
| Trades taken | Sharpe: all / chosen / same number at random | Beats, of 100 draws | t of the difference at one swing | A day at a 20 % fall: all / chosen |
|---|---|---|---|---|
| A, expected size in the upper half | 2.97 / 3.00 / 2.76 | 96.2 | **0.11: fails** | 0.283 / 0.363 % |
| B, in the upper fifth | 2.97 / 2.40 / 2.56 | 19.8 | **-1.38: fails** | 0.283 / 0.240 % |

- The size sorts trades better than chance (A), but holding fewer trades costs as much as it brings. A's gain at a 20 % fall hangs on one worst fall.
- Looked at beside, no proof (6 looks by bar, 3 tables by fifth): only the hourly strategies gain, 1.72 to 2.16 (t 1.22, over 99.9 of 100 draws). Their trades by fifth of expected size, small to large: Sharpe 0.09, 0.58, 0.82, 1.82, 1.73. **An hourly trade taken when little movement is expected earned next to nothing.** To be tested on new days or new coins only.

## 10. The strategy the replay holds most hangs on midnight (`midnight.py`)
"First up day in a fall, sold" (074-01.b1.d2), its own plan and the bot's engine, our 25 coins, Kraken spot, to 2021, 9.5 bps, no funding. At midnight it gives the committed record (17,998 coin-days of 17,998, largest gap 5e-8).
| Days closing at (UTC) | Sharpe | t | Per dollar traded, bps (cost 9.5) |
|---|---|---|---|
| **00 h (the bot's)** | 0.90 | 2.19 | 51.1 |
| 06 h | 0.45 | 1.10 | 33.1 |
| 12 h | 0.02 | 0.05 | 5.4 |
| 18 h | 0.26 | 0.62 | 11.6 |

The three others average 0.27 of midnight's Sharpe; under half was the line written before. Each Sharpe has an error of about 0.4, so one clock alone would not settle it. Its years from 2022 were not read here.

## 11. The bot's replay on the coins of the time: not flattered by our coins (`bot_at_the_time.py`, every line in `bot_at_the_time.md`)
The same strategies, weights and windows, by the bot's own engine, 2018-09-02 to 2021-12-31, on each day's 25 most traded coins, dead ones in. Expected before: half to three quarters of the replay's Sharpe. **Wrong: all of it.**
| Book | Sharpe | By year, 2018 to 2021 | Earned per dollar traded, bps (cost 9.5) | A day at a 20 % fall |
|---|---|---|---|---|
| The replay as it is (our 25, Kraken) | 2.95 | 2.84, 2.68, 3.36, 3.04 | | 0.29 % |
| All coins of the time | 3.03 | 2.60, 2.84, 3.23, 3.80 | | 0.21 % |
| Ours among them | 2.85 | 2.55, 2.84, 3.10, 3.04 | 52.4 | 0.20 % |
| The others, never chosen | 2.99 | 2.55, 2.50, 3.09, 4.32 | 54.9 | 0.22 % |

- **The list of the time does as well, not better:** 3.03 less 2.95, 5 to 95 of 100: -0.28 to +0.46. Ours less others per dollar: -11 to +7 bps.
- **By bar:** daily 92 ours, 85 others; hourly 27 and 38 (others better, beyond luck); **4 h 64 and 47: the one bar "in part" flattered, beyond luck**. By brief: of 22 lines none is under half; 5 "in part": 133, 136 (beyond luck), 074, 076, 034 (uncertain). 22 lines read at once: one or two would stand out by luck alone.
- **The worst fall is deeper on Binance's list:** at equal risk 1.4 times the replay's, so less a day at a 20 % fall. Ours among them fall as much, so it is not the other coins; prices, fewer coins or equal shares, not separated.
- **What it does NOT say.** The strategies were confirmed on our coins on ALL years, these included. The other coins lived the same days (their book follows the replay at 0.82), so they are free of the choice of the COINS, not of the choice of the STRATEGIES. The rules above the script said "almost" free of the second: too strong. Section 10 (midnight) is such a doubt, untouched by this. Nothing here is about 2022 on.
- **Checks:** the three Sharpes found again by separate code from the same coin-days (3.03, 2.85, 2.99). Coins that stop inside a window counted to their last day (added before the reading). Run: 6,574 coin-windows of 8,597 asked (ours 81 of 100, others 74): the rest is too young for the warm-up. One strategy of 77 could run nowhere (its warm-up; 2 % of the weight of one window).

## 12. The five daily strategies held most after 074-01, on four clocks, to 2021: they hold (`midnight_more.py`, `midnight_more.md`)
Expected: 0.5 to 0.8 of midnight's Sharpe on the other clocks. **Found: 1.11 times.** All five hold (122-02.d1, 036-01, 122-02, 031-01.g1.d1, 134-01).
| Sharpe of the five together, days closing at | 00 h | 06 h | 12 h | 18 h |
|---|---|---|---|---|
| | 1.32 | 1.46 | 1.54 | 1.38 |

Midnight less the others: 5 to 95 of 100 from -0.53 to +0.21. Proof at midnight: the committed record's own returns, to 5e-8 (031-01.g1.d1 on 16,428 coin-days shared of 17,035: 607 of the record not run here, 122 run here only). Two of the five are of one brief; by brief 1.09.

## 13. The 60 daily strategies held from 2022, midnight or noon (`noon_lines.py`, `noon_lines.md`)
Read after 2021 for this measure alone, on the study session's opening, from runs already made (`../../noon/`, `../../joined/`), to 2026-08-31.
- 44 have 26 weeks or more: **4 lean on midnight** (2.2 expected by luck; as many or more 18 times in 100), 1 on noon; midnight is better in 20 of 44.
- By kind, midnight / noon: sells short 0.10 / 0.21; reads the weekday 1.39 / 0.99; buys after a fall 0.95 / 0.63; buys after a rise 1.14 / 0.98; all 1.67 / 1.31. No difference beyond its error.
- **074-01.b1.d2, which hung on midnight to 2021 (section 10), does not from 2022: -0.04 at midnight, 0.11 at noon.** It earns nothing on either clock with the largest weight of the daily ones (7.8 %): its result to 2021 looks more like luck than like something true of midnight.

## 14. "A daily strategy must also earn at noon": not worth proposing (`noon_rule.py`, `noon_rule.md`)
Rules, bars and expectations written before the result. The 75 daily strategies the replay ever held, run on days closing at 12 h UTC; at each window the rule reads only the windows before. No coin-window failed.
Without the rule, the replay's days are found again exactly (2,898 days). Only the speed of the reading was changed after it was written, tried on made-up files before the real ones.

| 2018-09 to 2026-08 | Without | A: earned at noon | B: noon at least half of midnight |
|---|---|---|---|
| Sharpe, on spot | 2.38 | 2.34 | 2.12 |
| Difference (5 to 95) | | -0.04 (-0.10 to +0.03) | **-0.26 (-0.44 to -0.07)** |
| From 2022, on the prices the bot trades | 1.77 | 1.78 | 1.57 (difference -0.41 to +0.06) |
| Strategy-windows left out, of 510 | | 30 | 139 |
| Does better than, of 100 random removals of as many | | 25 | 0 |
| Reading | | CHANGES NOTHING | **COSTS** |

- Expected: A changes nothing (yes, though it leaves out 1 in 17, not 1 in 10); B leaves out 1 in 4 (yes, 27 %) and costs a little (it costs more than that, and at least 99 random removals of 100 cost less). B is lower in every year but 2026.
- **Hanging on midnight in one period says little of the next.** Of 44 strategies seen in both, 13 lean to 2021 and 10 from 2022 (noon under half of midnight); 4 in both, for 3.0 if the two periods had nothing to do with each other (4 or more: 33 times in 100). The four: 031-01.g1.g1.d2 (midweek fall near the yearly low), 031-01.g1 (weekly gains into Saturday), 022-01...b1 (rebound after large daily falls), 011-01...d2 (weekend fall after a decline). Being on this list is not a reason to drop one.
- "Leans" here is a plain ratio, looser than section 13's count (4 beyond their error): the two counts do not contradict each other.
- Seen after the result, so an idea and not a finding: the five weekend strategies (011-01) all lean to 2021. For them noon changes the idea itself ("the weekend" then runs from Saturday noon), so the measure is unfair to strategies that read the weekday.
- Limits: every strategy was confirmed at midnight on all years, those after included, so the book without the rule is flattered and part of B's cost may be that luck; it does not explain why random removals do better. The rule lets no other strategy in for one it leaves out. One other hour tried (12 h). From 2022 noon days are on the prices the bot trades for the windows held, on spot for the others.
- **To the operator: do not adopt it, in either form.** 074-01.b1.d2 (no gain since 2022 on either clock, largest daily weight) is a matter of recent results, not of the closing hour: rule A never leaves it out, and no rule on that was tried here.

## Distance to 2 % a day (alone, at a 20 % worst fall, sizes chosen knowing these days)
| | A day | Of the way | Money borrowed |
|---|---|---|---|
| The bot, same days | | 11.5 % | |
| OWN16 (25 of the time) alone | 0.20 % | 10.0 % | 5.9 times the money on the coins |
| The bot with a quarter of the risk in it | | 14.8 % | |
| The waited 4-hour rise alone | 0.16 % | 8.1 % | none |
| The bot with a quarter of the risk in it | | 11.6 % | |

What would bring it closer: not deciding more often (section 4), nor waiting for larger moves (fewer trades). A gain that is not the market's rise: OWN16 is the only one here, and its Sharpe (about 1.6) and the 25 coins it needs are its limits.

## For the other directions: `share/`
| File | Gives | Unit | Why it can't leak |
|---|---|---|---|
| `candles.py` | Binance spot candles, 15min to 1d, 2017-08 to 2021, 20 coins (run once to fetch, 25 s) | USDT; stamped at the bar's start | nothing after 2021-12 is fetched; a bar holds its own time only |
| `large_moves.py` | `expected(px, hours)`: size of the next move; `largest(S)`: in the largest fifth | fraction (0.01 = 1 %) | fitted on earlier years only; `test` changes the future and nothing before moves |
| `../unseen_coins.py`, `../at_the_time.py` | the 25 most traded coins of each day to 2021, dead ones included (`merged(bar)`, `members(px, bar)`; first `candles.py`, `unseen_coins.py fetch`, `unseen_breakouts.py fetch`, 4 minutes); without the 4 final coins | True / False by bar and coin | chosen on the 30 days before |
| `signals/` (`../write_signals.py`) | 33 signals, failed ones too: the 10 patterns at 1h, 4h, 1d; the 4-hour rise, at once and waited; OWN16 | the common format | known at the bar's close |
| `fractal_table.md` | follow-through or return by scale | F in %, t | a measure, to 2021 |

**For direction 5 (they fail on the fee, or wait for a return of the price):** at 1 h, `agit_down_bar`, `wide_low_close`, `heavy_low_close` of `patterns.py`, all or before a large forecast move. t at the maker cost, only if filled: 4.2 to 8.3 on Kraken, 2.3 to 4.3 on Binance. They fade within the hour: the order must be in place before. The return of 15-minute moves is under any cost but the maker's.

A defect of `fast.py` (the way out missing in a trade's net) was found here and is fixed; these tables are on the fixed one.

## Not looked at
The own part with something beside the price (volume, funding, attention); groups of coins that move together (one leads, the others follow); the size forecast to set the size of the bot's own trades; the short side alone; anything after 2021.
