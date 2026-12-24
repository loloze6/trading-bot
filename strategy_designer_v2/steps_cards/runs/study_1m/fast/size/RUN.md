# Direction 8, size (started 2026-12-23, 23:58 Paris)
Question: the size of a move is easier to forecast than its way: can it be turned into money? Everything below stops at 2021-12-31; nothing later was fetched or read.

## State (2026-12-24, 01:35 Paris): the final mix was run once and FAILS its mark; nothing of this direction is running
**The finding of this direction, corrected 2026-12-24 00:46 Paris: the state (calm or agitated) says what follows a FALL, nothing after a rise.**

**Variants tried: 117. FALLS IN AGITATION (`falls.py`) passes the bar on our 25 coins (t 4.40) and misses it on the 25 most traded at the time (t 3.08 with a quantity bought once, 3.6 asked).** Not found: the checker has not rebuilt it, and 2022 on has not been read (waits for the study session's yes).

## The candidate
Every 4 hours, for each coin: if its last 24 hours moved much more than its usual (the highest fifth of the year before) AND it fell, buy a piece sized by the fall; each piece is held 24 hours. Never sells short. Market orders. On our 25 coins:
| To 2021, after 9.5 bps a side and funding | bps per dollar traded | Sharpe | t (asked 3.6) | 4 h late | Double cost | Years up |
|---|---|---|---|---|---|---|
| **25 coins, Kraken, 2016 to 2021** | 125.7 | **1.85** | **4.40** | 1.71 | 1.69 | 6 of 6 |
| 25 coins, Binance, from 2018 | 112.6 | 1.82 | 3.61 | 1.58 | 1.63 | 4 of 4 |
| 124 other coins, Binance | 105.2 | 1.69 | 3.38 | 1.51 | 1.53 | 4 of 4 |

Kraken: 0.83 trade a day, right 75 times in 100, 423 bps a trade after costs (the exit's cost missing, about 10), win 1.8 times the loss; 0.12 % of the account a day with 6.5 % of the money at work; worst fall 21 %; correlation with the bot -0.01 by 7 days, 0.38 by day; a quarter of the risk in it: 2.65 becomes 2.69 (Binance 2.75).
| Attack (Kraken / Binance) | Result |
|---|---|
| A fall without agitation (control) | t -0.36 / -0.09: nothing |
| Agitation after a rise, bought (control) | t 1.41 / 0.17: little |
| The same positions at random days | gain 284 % against 47 % on average, 0 of 1,000 draws above / 182 against 12, 0 |
| The market's own return taken out | t 2.93 / 3.14 (it carries 0.13 of the market) |
| Without the 10 best days; the 5 best coins | t 3.21, 3.34 / 2.21, 2.96 |
| 20, 30 bps a side | t 3.99, 3.59 / 3.18, 2.77 |
| Coins up | 17 of 17 / 20 of 20 |
| 8 neighbours | Sharpe 1.59 to 2.00 / 1.35 to 2.01 |

**What it pays in a panic** (`paid.py`; the rule asked for a Sharpe over 1 at the worst price of the first minute): on top of 9.5 bps a side
| | Spot, from 2018 | Perpetual, from 2020-04 |
|---|---|---|
| As judged | 1.80 | 2.35 |
| 1, 5 minutes later | 1.76, 1.73 | 2.31, 2.30 |
| Every order at the worst price of 1 minute; of 5 | 1.45; 0.93 | 1.94; 1.39 |

**Years never used before** (`before2016.py`, rule written before: Sharpe over 0.5 and more than 90 of 100 random draws; Bitfinex, BTC and LTC, 2013-11 to 2015): **supports it.** Sharpe 0.89 (t 1.30, two coins only), 0.91 one bar late, 73.7 bps a dollar, 32 random draws of 1,000 above. In 2014, when the two coins lost, it won 26 %. Controls: a fall without agitation -1.34, a rise in agitation 0.14.

**Against it:** it buys, and these were mostly rising years: part of the t is the market (2.9 to 3.1 without it). The big days are few (March 2020, May 2021). It was the 5th of 5 parts of a lead, looked at after the lead was read; the 124 other coins had been used by that lead too. Kraken Futures' own spread and depth in a panic were not measured (Binance's minutes stand in).
The final reading waits; its script (Kraken's mark price beside Binance, rule 16) is written after the study session's decision.

## On the 25 coins most traded AT THE TIME: it stands, and misses the bar (`top25.py`, now the main figure; 2018-08-26 to 2021)
| | Got | Asked |
|---|---|---|
| Sharpe, t after costs | 1.73, **t 3.17** | t 3.6 (107 variants): **missed**; Sharpe 0.5 (rule 17): held |
| One bar late; double cost; 20 bps a side | 1.55; 1.56; 1.54 | above 0 |
| Per dollar traded: ours, the others | 95, **115** bps | no flattery from our choice of coins |
| Coins up | 78 of 92 | |
| Years 2018 (4 months) to 2021 | -0.19, 2.31, 1.50, 2.48 | |
| Falls without agitation (control) | 0.29, t 0.54 | |
| Market taken out | t 2.57 | |
| **Without the 10, 20 best days of 1,224** | **t 1.65, 0.5** | |
| Distance to 2 % a day | 0.12 % at a 20 % worst fall: 6 % of the way | |

**It is a bet on a few days**: the 20 best carry it. More of them only come with more coins that fall on different days, and coins fall together.

## Is it the same bet as the others'? (`top25.py same`; daily gains to 2021, FALLS on that list)
| Beside | Correlation 1 day, 7 days | FALLS once the other is taken out, t | The other alone, then with a quarter of the risk in FALLS |
|---|---|---|---|
| learning_trees_4h | 0.06, 0.32 | 2.73 | 4.14, **4.40** |
| scales own16 | -0.04, 0.07 | 3.34 | 2.19, 2.66 |
| premium avg24 long | 0.31, 0.05 | 2.46 | 1.46, 1.78 |
| the bot | **0.37**, 0.01 | 1.22 | 2.95, 3.02 |

- The model: neither the same nor quite separate by the marks written before (same: over 0.6; separate: under 0.3). Where FALLS holds, the model is long 38 times in 100, short 29, out 33.
- **Corrected: "correlation with the bot about 0" was the 7-day figure only.** By 1, 2, 3 and 30 days it is 0.37, 0.39, 0.34, 0.33: both gain on the days after a crash. Little of FALLS is new beside the bot.

## With a quantity bought once (`once.py`): these figures replace the ones above
fast.py keeps a position's size constant, so it buys all the way down in a fall for free. Counted as an account would live it:
| | Sharpe | t | One bar late | Double cost | Without the 10, 20 best days, t | Bot, then with a quarter of the risk in it |
|---|---|---|---|---|---|---|
| **25 most traded at the time** | **1.68** (1.73) | **3.08** (3.17) | 1.49 | 1.50 | 1.54, 0.40 | 2.65, 2.69 |
| 25, Kraken, from 2016 | 1.80 (1.85) | 4.30 | 1.68 | 1.64 | 3.09, 1.99 | 2.65, 2.59 |
| 25, Binance | 1.76 (1.82) | 3.49 | 1.53 | 1.56 | 2.06, 0.97 | 2.65, 2.67 |

## Crossing 4: the state as a condition on patterns' signals (`crossing.py`; families fixed before by direction 4's own definitions)
Gain before costs, bps a day held, less the coin's average (Kraken to 2021):
| | Calm | Between | Agitated | Signals in the order predicted |
|---|---|---|---|---|
| Rules that follow, 4 h; 1 h | 53; 77 | 49; 34 | **-27; -111** | 8 of 10; 9 of 10 |
| Rules that expect a return, 4 h; 1 h | -51; -75 | -52; -60 | **21; 56** | 6 of 8; 6 of 8 |

Asked before: 14 of 18 at both; found 14 and 15. It seemed to hold on rules written by another direction (corrected below: not on the coins of the time).
| 4 h, after costs | Sharpe | t (3.6 asked) | One bar late | 2016 to 2021 |
|---|---|---|---|---|
| Follow, always | 0.76 | 1.86 | 1.05 | 0.42, 2.35, 1.08, -0.39, 0.67, -0.29 |
| **Follow, out of agitation** | **1.64** | **3.90** | 1.63 | 2.99, 3.41, 2.27, **-0.23**, 1.26, **-0.03** |
| Return, always | -1.46 | -3.58 | -1.44 | |
| Return, in agitation | -0.06 | -0.15 | 0.10 | |

Follow out of agitation **fails** the bar by its years (2 of 4 above 0, 3 asked). I then supposed the bot would also gain by standing aside in agitation: measured below, false.

### The same on the bot's TRUE positions (`bot_true.py`; link with bot_daily 1.0): confirmed, and the two variants proposed were NOT run
| bps a day held, net, 2018-09 to 2021 | Calm | Between | Agitated |
|---|---|---|---|
| All bets | -2 +/- 23 | 38 +/- 12 | **149 +/- 31** |
| With the last 24 h move | 6 +/- 23 | 15 +/- 14 | **94 +/- 36** |
| Against it | -10 +/- 33 | 55 +/- 18 | **193 +/- 45** |
| Daily; 4-hour; hourly strategies | 6; 195 (+/- 193); -33 | 50; 48; 19 | 158; 79; 151 |
| Share of the bot's gain (7 % on days of unknown state) | 2 % | 31 % | **59 %** |
| Share of the money held (7 % unknown) | 13 % | 52 % | 28 % |

Gate written before: a variant runs only if the bets it drops lost money. Neither did (94 and 149): nothing to drop, 0 variants spent. The strategies were confirmed on all years; day by day only.

## Coins that died, on the list of the time (`dead.py`)
| | Coins | Up | Gain, % of the account | bps a dollar |
|---|---|---|---|---|
| Removed from Binance by 2021-12 | 5 | 4 | 2.6 | 92 |
| Still listed, under a tenth of their highest | 2 | 1 | 2.0 | 51 |
| The others | 85 | 72 | 136.5 | 100 |

Worst coin: TFUEL, -1.45 % of the account; worst single piece: -52 % in its day (MATIC, 2020-03-11). No coin was held when removed. Only 7 dead coins: few to judge by, and 2022 had many more.

## Leaving sooner, on the model's trades (`hold.py`, 3 variants): NO
| Sharpe (Binance; Kraken) | | Against the base | t of the difference |
|---|---|---|---|
| Base, learning_trees_4h rebuilt | 3.77; 2.98 | | |
| Trades my finding calls wrong leave after 2 h | 3.52; 2.68 | -0.25; -0.30 | -1.8; -2.3 |
| Trades with a large size expected leave after 2 h | 2.25; 1.65 | -1.52; -1.33 | -6.1; -5.6 |
| The others leave after 2 h | 2.39; 1.67 | -1.38; -1.31 | -5.3; -5.2 |

Its gain does not stop after two hours: 9, 14, 8, 9 and 7 bps an hour at hours 1, 2, 3-4, 5-8, 9 and more. Trades my finding calls right earn more an hour than those it calls wrong (11 to 21 against 3 to 11), but the wrong ones still earn: no reason to cut them.

## The bot by state (`bot_by_state.py`, a table): the REVERSE of what I expected
v28's replay to 2021, equal weights over its strategies, engine's costs. Link with the bot's own days 0.88, a little under the 0.9 I had asked: it speaks for the strategies, nearly for the bot.
| bps, net, +/- error | Calm | Between | Agitated |
|---|---|---|---|
| A day held | -7 +/- 16 | 29 +/- 11 | **103 +/- 26** |
| of which against the last 24 h move | -12 +/- 23 | 43 +/- 17 | **149 +/- 39** |
| of which with it | 1 +/- 18 | 14 +/- 14 | 53 +/- 33 |
| A trade, by the state at its entry | 17 +/- 9 | 40 +/- 8 | 126 +/- 20 |
| Share of the days held | 11 % | 57 % | 31 % |

**The bot must NOT stand aside in agitation: it earns most there**, mostly against the day's move. It already holds the bet of FALLS, which explains their link (0.38) and why FALLS adds nothing beside it. In calm it earns nothing, on 11 % of its days. The strategies were confirmed on all years, these included.

## The state as a condition on four named signals, coins of the time (`four.py`, 4 variants): it helps NONE, and hurts three
Rule: stand aside in a coin while it is agitated.
| | Sharpe alone | Out of agitation | t of the difference | Same state moved in time: draws that do as well or better | Gain before costs, bps a day held: out, in agitation |
|---|---|---|---|---|---|
| heavy_breakout (scales) | 2.28 | 1.69 | -1.6 | 98 of 100 | 115, 197 |
| golden, 4 h (patterns) | 1.13 | 0.54 | -2.3 | 99 of 100 | 18, 60 |
| breakout_vol, 4 h (patterns) | 1.25 | 1.20 | -0.2 | 27 of 100 | 40, 45 |
| OWN16 (scales) | 2.16 | 0.26 | -3.2 | 40 of 40 | 41, 147 |

Written before: help expected for golden and breakout_vol: wrong; none for OWN16: it is worse than that, **OWN16 earns most of its money in agitation**. Bases equal scales' own figures (t 4.17, 3.96).

## The finding, corrected at its root (`root.py`)
Next 24 hours, 4 hours late, bps beside the average day, +/- error:
| | After a rise: calm | between | agitated | After a FALL: calm | between | agitated |
|---|---|---|---|---|---|---|
| 25 most traded at the time | -36 +/- 22 | -9 | -1 +/- 25 | **-58 +/- 19** | 10 | **105 +/- 31** |
| Our 25, Binance | -29 +/- 22 | -10 | 9 +/- 29 | **-66 +/- 25** | 7 | **100 +/- 24** |
| Our 25, Kraken from 2016 | -24 +/- 20 | -11 | 18 +/- 28 | **-63 +/- 22** | -4 | **117 +/- 26** |

**The state says what follows a FALL (it goes on in calm, comes back in agitation) and nothing after a rise.** "The size tells the way" was too broad. The crossing on patterns' rules (above, Kraken, our 25) seemed to confirm it for rules that follow; on the coins of the time that does not hold: do not use the state to stand aside from a rule that buys strength.

Signals shared (`share_all.py`, `share/signals/`): `falls`, `state_sign`, and `state` (1 calm, -1 agitated: a condition for others' signals).

| Test | Variants | Asked | Best t (25 coins) | Answer |
|---|---|---|---|---|
| 1. Two stop orders around the price, 1, 4, 24 h, followed or faded, by size expected (`breaks.py`) | 54 | 3.3 | 0.25 | failed; 2019 to 2021 only (the shared forecast has no value on Binance in 2018) |
| 2. The same after a calm or in agitation, against the coin's own usual swing; range before the European or US open (`states.py`) | 22 | 3.3 | 2.44 | failed; after a calm breaks go on |
| 3. "After a calm" on 124 other coins, and on 2016-2017 (`elsewhere.py`) | 3 | 2; Sharpe 0.5 | - | coins failed (t 0.96), years held (Sharpe 1.47) |
| 4. Fading breaks in agitation without protection (`sign.py A`) | 8 | 3.3 | 1.52 (2.29 with a resting order) | failed; a trade lost up to 246 % |
| 5. No order at a level: the state gives the WAY (`sign.py B`) | 12 | 3.3 | 2.59 Kraken, 2.69 Binance | failed; the lead |
| 6. The lead on 124 other coins; its smooth version (`sign2.py`) | 2 | 2 on the others; 3.6 | 2.34 (smooth) | **others held: t 3.55** |
| 7. Whose move comes back: the market's, the coin's own, falls only (`parts.py`) | 5 | 3.6 | **4.39** (falls); market 3.35; own -3.08 | **falls passes**; the coin's own part does NOT come back, so it cannot be hedged |
| 8. The candidate on 2013 to 2015 (`before2016.py`) | 1 | Sharpe 0.5 | - | held: Sharpe 0.89 |

## What was learnt
1. **A size alone brings nothing.** On minutes whose way is drawn at random (same sizes) stop orders lose their costs: 75 of the 76 variants of tests 1 and 2 have a Sharpe under 0.25, none a t over 0.8. The money can only come from a tie between one move and the next.
2. **The size decides that tie** (corrected below, `root.py`: true after a fall only)**.** After a calm (the last day's swing in the lowest fifth beside the coin's usual one) a move goes on; in agitation (highest fifth) it comes back. Calm > all > agitated in all three samples of test 3. It is the reverse of the first idea ("follow the break when a large move is expected").
3. **Stop orders lose 7 to 26 bps a trade to the fill** (the worse of the level and the next minute), beside 19 of fees. A protection in agitation loses more: the price crosses both ways.

## The first lead, replaced by the candidate: STATE SIGN (`sign2.py`, `signal(C, "ends")`)
Every 4 hours, for each coin: the move of the last 24 hours in its usual moves (30 days), cut at 1; bet WITH it in calm, AGAINST it in agitation, nothing between; held 24 hours (mean of 6 signals). Market orders.
| Days to 2021 | Earned per dollar traded (paid 9.5) | Sharpe | t | One bar (4 h) late | Double cost | Years up |
|---|---|---|---|---|---|---|
| 25 coins, Kraken, from 2016 | 37.8 bps | 1.09 | 2.59 | 0.93 | 0.69 | 6 of 6 |
| 25 coins, Binance, from 2018 | 34.0 | 1.36 | 2.69 | 1.06 | 0.85 | 4 of 4 |
| **124 other coins, never used before**, dead ones included | 44.2 | **1.78** | **3.55** | 1.51 | - | 4 of 4 |

Beside the bot: correlation -0.16 (Kraken); a quarter of the risk in it: 2.65 becomes 2.66 (Binance 2.72). Right 50 times in 100. The 9 neighbours all earn (Sharpe 0.55 to 1.65).
**Against it** (`attack.py`):
- the money comes from agitation, mostly from BUYING after a fall: longs 154 points of 199 on the others; on the 25 coins the shorts lose 17. The calm side gives nothing on the others (t 0.22).
- it lasts a day: 8 hours late Sharpe 0.6 to 1.0, 24 hours late it loses;
- without its 10 best days t is 2.4 on the others, 1.2 on the 25; without the 5 best coins 3.0 and 1.3;
- at 20 bps a side 1.3 and 0.75;
- the other coins share the same days as the 25: they prove it is not a choice of coins, not that it is not these years.

## How it is checked
`orders.py test` (fills by hand; same days as fast.py, correlation 0.99); `leak.py` (the future changed, nothing before moves); ways at random; the lead rebuilt with other accounting (`attack.py`: t 3.68 against 3.55).
In the headers written before 00:10 Paris I had put guessed clock times; replaced by "the commit's".

## Not looked at
Kraken's own spread and depth in a panic; entries at a resting order (direction 5); the holding time by size; the size expected as a filter for other directions' signals.

## Falls that go on in calm, sold (`calm_falls.py`, the last variant): FAILS, as expected
| 25 most traded at the time, 2018-08-26 to 2021 | Sharpe | t (3.6 asked) | One bar late | Double cost | bps a dollar (9.5 paid) | 2018 to 2021 |
|---|---|---|---|---|---|---|
| The rule | 0.57 | **1.05** | 0.55 | 0.17 | 21.6 | 0.79, 0.68, -0.23, 1.13 |
| Only coins with a perpetual, from 2020-02 | 0.52 | 0.72 | 0.52 | 0.19 | 21.3 | -, -, -0.13, 1.04 |
| Control: a calm rise sold | -0.43 | -0.78 | -0.54 | -0.82 | -3.4 | |

I had proposed it as "60 bps against 19 of costs": wrong, the 60 was beside an average day that rises 29 (corrected before the run). Without its 10 best days t is -1.2. Worst piece: a calm coin rose 79 % against it within 24 hours (DOGE, 2021-01-27).
**It goes against the bot**: link -0.22 by day, and on the bot's 20 worst days it gains 1.0 of its usual days (1.6 with a perpetual). Seen after the result, and 0.011 % a day: a trait, not a reason to keep it.

## How the survivors are combined (`mix.py`; asked by the study session, fixed before any reading of 2022 on was known here)
**The rule.** Each bet gets an equal part of the risk by its own past swing (the larger of 90 days and all its past, known the day before); the bot counts as 2 parts. Together 1.3 % of the account a day. The bets may never ask for more than 1 x the account, counted on the most money each ever needed, cut alike BEFORE any fill.
**The version that runs is the one the study session accepted, commit 0a49a39778d, before any reading: swing 1.3 % a day.** Twins has since been broken by a checker: it is simply not named in `final`. I had remade the choices without it (swing 1.4 %, the table below, `mix_without_twins.json`); that version is NOT used, and `mix.py`, `mix_choices.json`, `mix.json` are back to the accepted ones. The figures differ by 0.002 % a day at most.
| Choice | Figure | Why |
|---|---|---|
| The bot's parts | 2 | written before: 2 unless 1 is better by 0.1; 2 gives 2.86 on average, 1 gives 2.75 (days to 2021, new bets at half gain) |
| Cap | 1 x the account | in the worst hour to 2021 the purchases lost 18 % of the money used: an hour like it stays inside a 20 % fall. No borrowing |
| Swing | 1.4 % a day | the largest with a 20 % worst fall for all together, half gains, learning at 15 bps, without the cap |
| Most money at size 1 | bot 0.18, learning 1, limits 0.67 | measured to 2021 |

**To 2021, 2018-11 to 2021-12** (whole gains are a ceiling; HALF = each new bet keeps half of its gain; learning at 15 bps; 9.5 and 20 in `mix_without_twins.json`):
| | Sharpe whole, HALF | A day at a 20 % worst fall: whole, HALF | HALF, share of 2 % | HALF: worst day; money it may ask for | **As the rule runs, HALF**: a day, worst fall |
|---|---|---|---|---|---|
| the bot | 2.62 | 0.205 % | 10 % | -12 %; 4.3 x | **0.145 %**, 9.9 % |
| learning | 2.85, 1.44 | 0.214, 0.074 | 4 % | -6; 0.4 | 0.092, 25 |
| limits | 2.91, 1.47 | 0.152, 0.069 | 3 % | -19; 2.5 | 0.035, 8 |
| **bot + learning** | 3.42, **2.84** | 0.366, 0.238 | 12 % | -12; 4.2 | **0.159**, 11.8 |
| bot + limits | 3.30, 2.77 | 0.239, 0.189 | 9 % | -12; 4.2 | 0.095, 8.1 |
| learning + limits | 3.98, 2.01 | 0.262, 0.119 | 6 % | -13; 2.3 | 0.060, 14 |
| all three | 3.96, **2.98** | 0.336, 0.227 | 11 % | -10; 4.3 | 0.105, 7.6 |

- With learning at 9.5 bps the best subset at half gains is 15 % of the way to 2 % a day; at whole gains, a ceiling, 22 %.
- **Money is the limit, not risk.** The column "at a 20 % fall" needs 4 to 5 times the account ready. Without borrowing, adding limits to the bot raises the Sharpe and LOWERS the gain a day (0.145 to 0.095), because the money it may need is taken from the bot. Only bot + learning earns more than the bot alone (0.159; at 20 bps equal, 0.144).
- limits uses 0.4 % of the account on average and must keep 67 %. How that money is reserved is worth more than another bet.
- Not in these figures: falls inside the day (limits: 11 to 13 % at size 1 where midnights say 5), the cost of changing sizes, the netting of two bets on one coin.

**THE rule is commit 0a49a39778d (confirmed by the study session, 2026-12-24 01:01 Paris; a passing version at 1.4 %, 646eff7fee2, is not used).**
**After the readings:** `VENV_PYTHON size/mix_beside.py final learning=FILE limits=FILE positions=FILE`, only the bets that passed. It checks that the rule is the accepted one, runs `mix.py final` once, then prints BESIDE the shared room at 67 %, which decides nothing (it needs the bot's positions from 2022 on). No choice is left. Kept if Sharpe is 0.2 over the bot alone AND it earns at least as much a day (accepted by the study session as written, before any reading; I had added the second condition after seeing the first table). `dry` proves the path on 2021.

## The money kept for waiting purchases (`reserve.py`: arithmetic to 2021, no variant; it changes nothing in the final run)
**Kraken's margin is not the limit** (1 to 10 % of an order for the smallest sizes on our coins, public list of 2026-12-24). What must be kept is room for the LOSS if they fill together: in the worst hour 18 % of the filled money was lost on our coins, 22 % on the coins of the time.
**The condition for 20 % in an hour: the bot's longs + the purchases filled stay under 1.14 x the account on our coins, 0.89 on the coins of the time.** So the cap of 1 holds the 20 % on our coins, not on the others (22 %).
| Most money filled together | Size | If ALL orders fill | Worst hour: our coins, coins of the time | The same if all fill | A day alone, whole, half |
|---|---|---|---|---|---|
| 67 % | 1.0 | 100 % | -11.8, -13.0 % | -17.6, -22.4 % | 0.048, 0.024 % |
| 40 % | 0.6 | 60 % | -7.0, -7.8 | -10.5, -13.4 | 0.029, 0.014 |
| 25 % | 0.37 | 37 % | -4.4, -4.9 | -6.6, -8.4 | 0.018, 0.009 |

A smaller reserve is only a smaller bet: gain and loss shrink alike. **What costs is keeping that room apart from the bot's**, whose money at work is 0.16 of the account on average (0.62 on 1 day in 100, 0.98 at most), and its longs 0.13 on average, 0.44 at most, on the purchases' 20 largest days:
| Half gains, a day (the bot alone 0.144 %, Sharpe 2.97) | Kept apart: the bot's room is always 1 - R | **Shared: the purchases get what the bot leaves free that day** | Purchases cut, of 100 days |
|---|---|---|---|
| R 67 % | 0.073, Sharpe 2.90 | **0.165**, 3.09, worst fall 14 % | 8 |
| R 40 % | 0.103, 3.11 | 0.158, 3.07, 12 % | 1 |
| R 25 % | 0.119, 3.08 | 0.153, 3.04, 11 % | 0 |

Every hour, before placing: orders = the smaller of R and what the bot's positions leave of the account. Then a reserve costs the bot nothing. Limits: positions read at midnights; the bot could buy in the same hour the purchases fill, so its own new orders must look at the same room.

## THE FINAL MIX, 2022-01-02 to 2026-08-31, run once (`mix_final.json`, rule 0a49a39778d): NOT KEPT
limits failed its reading; learning_trees_4h passed, weakly, and is the only new bet (Kraken Futures' mark price, from 2022-03-22, chosen by the study session before the run).
| | Bot alone | Bot + learning | Mark accepted before |
|---|---|---|---|
| Sharpe | 1.77 | 1.86 | +0.2 asked, **+0.09: missed** |
| A day | 0.0696 % | 0.0755 % | at least as much: met |
| Worst fall; worst day | 11.5; -6.5 % | 13.3; -7.7 % | |
| Sharpe 2022, 23, 24, 25, 26 (to Aug) | 1.57, 2.62, 3.02, 0.99, 0.09 | 1.38, 2.91, 3.60, 0.87, -0.11 | |

Beside, deciding nothing (`mix_report.py`, same days, the bot at 0 on the 13 days its file has no row):
| | Sharpe | Over the bot | A day | Worst fall | **A day at a 20 % fall** |
|---|---|---|---|---|---|
| Bot alone | 1.77 | | 0.069 % | 11.5 % | **0.120 %** |
| learning at 9.5 bps | 1.86 | +0.09 | 0.076 | 13.3 | 0.113 |
| 12 bps | 1.72 | -0.05 | 0.069 | 15.0 | 0.092 |
| 15 bps | 1.54 | -0.23 | 0.062 | 17.3 | 0.071 |

- Its extra gain a day is paid by a deeper fall: at the same 20 % fall the mix earns LESS than the bot. All its help is in 2023 and 2024; it hurts in 2022, 2025 and 2026.
- The difference of Sharpe is uncertain: -0.13 to 0.33 (5 to 95 of 100 draws), 0.2 or more in 23 draws of 100. The days do not show it helps; nor that it cannot.
- Link of learning with the bot 0.32 by day from 2022 (0.14 to 2021).

## Next
Nothing is left to run. FALLS keeps its reading unspent. No variant of this direction is left to try.
