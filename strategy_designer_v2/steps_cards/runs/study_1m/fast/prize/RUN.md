# How much is there to win, and how right must one be? A map (asked by the study session, 25 December 2026, 16:36 Paris)

# Written before any figure
**Known** (fact A1): long on every up day, 24 live coins: 1.42 % a day in 2022-24, 1.27 % in 2025-26; the prize did not shrink. **The question:** at each speed and for each kind of bet, how right must one be to pay our cost, and to be worth it; and where did the signals we have had stand? No signal is searched, nothing is chosen.

**Words**
- *Speed:* the bet is held 1 hour, 4 hours, a day, a week, then taken anew. *Kind:* **own way** (the coin up or down) or **coin against coin** (the coin less the average coin of the moment: market out).
- *Prize:* what one who knew the next move would make, every coin held in equal parts, always the right side, after our cost each time he turns; bps a day on the account.
- *Link:* the correlation between a forecast and the move that follows, all coins and moments together. 0 = nothing, 1 = knows. *Share right:* how often the side is right with that link.
- *Fresh forecast:* made anew each time, owing nothing to the one before; the position goes with it, sized to hold 1 account on average. It turns over 1.4 accounts a period: the dearest case.
- **The line to pay:** the link at which gain = cost. **The line of Sharpe 1:** the link at which the whole book, all coins, makes a Sharpe of 1 after costs. For this the forecast's error is made of the coins' own moves of another time, so it is as alike from coin to coin as moves are (20 other times, each with its opposite).
- *Hard years* 2022, 2025, 2026 (to August); *good* 2020, 2021, 2023, 2024.
**Data.** Binance spot, hourly closes, free, the 25 research coins, 2020-01 to 2026-08-31, each after 90 days (XMR until Binance dropped it, PEPE from 2023; the five live coins without a record are left out, to be on the coins of the signals). Cost: ours by coin and year (`spread/by_coin.csv`; before 2022 as 2022; none for a coin: the dearest of the year). Funding apart.
**Signals put on the picture**, positions as they were kept: the bot (replay of finding 82, a line a day a coin); the learning model (its positions read once from 2022, `learning/tables/final_changes.csv.gz`; to 2021 `share/signals/learning_trees_4h`); the 106 effects netted (`price/tables/effects_positions.npz`, from December 2021). For each: its link with the move of the next hour, 4 hours, day, week; what it holds, what it turns over; **the link it needed to pay at the turnover it really had** = its cost a period / (swing of its position x swing of the moves). Own way, and coin against coin with its position less the average one. *Over or under the line* = its link over the link it needed.
**Four answers asked:** (1) the prize; (2) the two lines; (3) the signals against them; (4) where the line is lowest. For (4) also the 8 coins cheapest for their moves in the year, beside all.
**Expected.** Prize: grows with speed before costs, and after costs still largest at 1 hour to 4 hours; hard years 0.6 to 0.9 of the good ones. To pay: link 0.25 at 1 hour, 0.12 at 4 hours, 0.05 at a day, 0.02 at a week. Sharpe 1: 0.28, 0.15, 0.10, 0.12 own way; coin against coin lower at a day and a week (more separate bets). Signals: links of 0.01 to 0.05, the bot over its line in good years and on it in hard ones, learning and effects under at our cost. Lowest line for Sharpe 1: coin against coin, a day.
**Limits known before.** A forecast that says "nothing now" and waits needs less than the line: the map is for one who always bets. A slow forecast turns over less: hence the signals' own line. One link for all moments hides good moments. The signals were made knowing these years.
**Why this can't leak:** the perfect holder knows the future on purpose: it is a ceiling, not a rule. A signal's position is the one known at the hour's close; the move starts there. Nothing after 2026-08-31 is asked for.

# The map (25 December, 16:47 Paris; `map.py`, `tables/lines.csv`, `tables/signals.csv`)
> **CORRECTED the same day by `WHY.md`:** what is said below of the bot (its being right held, the market's rise is what left it) does not stand. By what one could know at the time, being right is two thirds of what the replay lost, and it is not told from 0 in 2025-26; in v8 it fell by nine tenths. Points 1, 2 and 4 are not touched.

**The prize hardly shrank (hard years 0.88 of the good ones) and the lines hardly moved. One must be right about 52 times in 100, day after day on 25 coins, for a Sharpe of 1. The lowest line lies between a day and a week; at an hour it is twice as high. The learning model's and the effects' links fell; for the bot see the correction.**

## 1. The prize: always the right side, after our cost, bps a day on the account
| | 1 hour | 4 hours | A day | A week |
|---|---|---|---|---|
| Own way, good years; hard | 1,481; **1,303** | 819; **724** | 371; **330** | 154; **128** |
| Coin against coin, good; hard | 800; **625** | 475; **383** | 228; **176** | 102; **74** |

Year by year, a day, own way, 2020 to 2026: 352, 521, 361, 257, 353, 341, 267. **The best year of the bot's recent past (2023, 2024) had no larger prize than 2022 or 2025.** Coin against coin lost more: 0.74 to 0.81 of the good years.

## 2. How right one must be (a fresh forecast each time, always in the market; hard years, good in brackets)
| | 1 hour | 4 hours | A day | A week |
|---|---|---|---|---|
| **Link to pay**, own way | 0.122 (0.117) | 0.063 (0.061) | 0.026 (0.025) | 0.010 (0.008) |
| coin against coin | 0.212 (0.186) | 0.108 (0.096) | 0.045 (0.037) | 0.016 (0.011) |
| **Link for Sharpe 1**, own way | 0.130 (0.125) | 0.077 (0.074) | **0.061 (0.054)** | 0.099 (0.078) |
| coin against coin | 0.222 (0.193) | 0.115 (0.103) | **0.060 (0.054)** | **0.054 (0.062)** |
| Share right for Sharpe 1, own way; against | 52.8; 58.5 | 52.0; 54.5 | **51.8; 52.4** | 53.6; 52.2 |

- **At an hour, cost is everything:** once paid, Sharpe 1 is next door (0.122, then 0.130). **At a week it is the reverse:** cost is nothing, there are too few bets (own way, all coins together are worth 1.8 separate bets, 1.5 at a day).
- Hard years ask a little more than good ones, by 4 to 13 of 100 at a day and under: smaller moves for the same cost, coins more alike. That is not what makes them hard.
- The 8 coins cheapest for their moves: an hour 0.101 instead of 0.130, 4 hours 0.064 instead of 0.077; nothing gained at a day (0.060), a loss at a week (0.102): fewer coins, fewer bets.

## 3. The signals we have had, before cost: their link, and the link they needed at the turnover they really had
| | Good years: link (error), over need | **Hard years: link (error), over need** | Gain a dollar traded, hard; cost, bps |
|---|---|---|---|
| **The bot**, a day, own way | 0.046 (0.013), 3.7 times | **0.042 (0.011), 3.0 times** | 24; 11 |
| coin against coin | -0.002 (0.007) | 0.013 (0.009), 0.5 | 6; 11 |
| The bot, a week, own way | 0.075 (0.033) | 0.036 (0.027) | 12; 11 |
| **Learning**, 4 hours, own way | 0.070 (0.011), 2.0 times | **0.016 (0.012), 0.5** | 6; 13 |
| coin against coin | 0.031 (0.005), 0.45 | 0.010 (0.004), 0.14 | 2; 12 |
| **106 effects**, 4 hours, own way | 0.033 (0.008), 0.96 | **0.002 (0.007), 0.06** | 0; 12 |
| coin against coin | 0.009 (0.003), 0.20 | 0.012 (0.004), 0.25 | 3; 12 |

(All speeds, all years: `tables/signals.csv`. At a week the errors are 0.02 to 0.05: nothing there can be told.)
- **The bot is the only one over its line in the hard years.** Its link did not fall beyond its error (0.046 to 0.042). Its gain a dollar traded did, 72 to 24 bps. In two parts: what comes from the link, 45 to 32 (smaller moves, a slightly smaller link); and what comes from being a little long in a market that rises or falls, **+27 to -8.** The second is the larger loss.
- So A1's "the being right shrank" holds for the learning model and the effects, **not shown for the bot**: what left the bot is mostly the market's rise.
- **The bot is under the line of Sharpe 1** (0.042 against 0.061), and it holds little: 3.5 % of the account at size 1. Its line is not quite the same thing: it waits, a fresh forecast always bets.
- **Coin against coin, no signal we had ever paid its cost** at a day or under, in good years or hard. Two do have a link there beyond 2 errors in the hard years: learning (0.010, 2.7 errors at 4 hours; 0.009, 5 errors at an hour) and the effects (0.012, 3.2 errors at 4 hours). Real, and 4 to 7 times too small.

## 4. Where the line is lowest
**Between a day and a week.** Own way at a day, coin against coin at a day or a week: all four of 0.054 to 0.061 in hard years, too close to rank (138 weeks). That is 1.8 to 2.4 right calls more than half in 100.
**No signal here stands on that line in the hard years:** the nearest is the bot, a day, own way, at 0.042. Coin against coin at that speed, the best measured is 0.016 (0.010).
What it does **not** say: that such a link exists. It says what one would have to bring, and how to recognise it: a link of 0.055 at a day shows at 5 errors in the hard years alone, since the errors there are near 0.01. **A daily signal that does not show on 2022, 2025 and 2026 together is not there.**

**Against what I expected.** Right: the prize largest at an hour, hard years 0.6 to 0.9 of the good, the lowest line at a day. Wrong: the link to pay is half of what I wrote at every speed; the bot is well over its cost line in the hard years, not on it; coin against coin asks more than own way at a day and under, not less.
**A fault mended before writing:** a coin not yet listed at the borrowed time gave a forecast without error, right each time; links to pay moved by 0.01 at most, the shares right by up to 9 points. No figure of that run was sent.
**Limits:** those written before; Binance's spot, XMR to February 2024 only; signals made knowing these years, the bot's strategies above all; learning positions on 20 coins to 2021; the good years of the effects are 2023 and 2024 only.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **The hard years had nearly the same prize** | 0.88 of the good ones own way, 0.77 coin against coin, a day | 2020 to 2026-08, 25 coins | moves a tenth smaller | - | the hard years are not poor, we were not right enough | `prize/tables/lines.csv` |
| **For Sharpe 1 the lowest line is a link of 0.054 to 0.061, held a day to a week** | an hour 0.13, 4 hours 0.077 | the same | under a day cost decides, above it the few separate bets | always in the market | the mark any new daily idea must reach | `prize/tables/lines.csv` |
| ~~The bot's link held in the hard years; the market's rise is what left it~~ **replaced, see `WHY.md`** | 0.046 (0.013) to 0.042 (0.011); gain a dollar 72 to 24 bps, of which the market's part +27 to -8 | replay on whole records | it is a little long | its strategies knew these years | do not look for what broke in the signals first | `prize/tables/signals.csv` |
| **Learning and the 106 effects lost their link** | 4 hours: 0.070 to 0.016; 0.033 to 0.002 | the same | unknown | coin against coin a small one stays, 4 to 7 times under cost | useful only on trades made anyway | `prize/tables/signals.csv` |

## Next question
**Can the small links that are real but do not pay (learning and the effects, coin against coin: 0.009 to 0.012) be used on trades the bot makes anyway?** They cost nothing there: which coin to buy first, or whether to wait an hour. It is a saving, not an engine: with a link of 0.01 on moves of 75 bps it is worth about 1 bp a dollar the bot trades. Small enough that I would do it only if nothing larger is waiting.
