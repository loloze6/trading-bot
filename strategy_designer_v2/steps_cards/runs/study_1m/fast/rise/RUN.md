# Dig 1, `rise`: the market's next rise as one question

An observation (BRIEFS.md rules 19 to 21), 2022-01 to 2026-08, our 25 coins, Binance spot prices, each year apart. **These years prove nothing alone.** No rule is proposed or chosen. No day after 2026-08-31 was read.

**In plain words.** Twenty signals speak of all coins at once. Together they saw something of the market's move in 2023 and 2024, the years of rise, and close to nothing in 2022, 2025 and 2026. Traded, they are right about 51 days in 100 in those hard years, on the few coins that are cheapest for their moves; 52 are needed to pay the cost.

| Script (definitions and guesses in its header, written before its results) | What it gives |
|---|---|
| `fetch.py`, `observe.py` | the signals; `table.md`: each signal, next 4, 24, 120 hours, by year; hot hours against the rest |
| `days.py` | `days.md`: the days before the best and worst tenth, seen and missed, how alike the signals are |
| `wrong.py` | `wrong.md`: what differed on the wrong days; why the years differ |
| `trade.py` | `trade.md`: how long it lasts; the trade on 5 coins and on all ours |
| `limit.py` | `limit.md`: what limits the worst days without seeing them |
| `book_two.py` | `book_two.md`: `depth`'s order book signal beside mine, detail by detail |
| `check.py` | the checks below |
| `share/` | the signals by hour, for the other directions |

## What was found
1. **The hard years show almost nothing.** 294 cells, 46 over 2 errors; with the signals slid in time, 12 usually, 23 at most in 95 of 100. By year: 3, 17, 21, 5, 0 (2022 to 2026). The three hard years give 8 of 174, what luck gives (about 7).
2. **At 4 hours four signals keep their sign in all five years** (model, agitation, coins just fallen, the crowd against), all small: a link of 0.03 to 0.05. In 2025-26 none of them pays its cost.
3. **The best days come out of agitation, the worst out of any weather.** Of 100 best days 34 began agitated and 10 calm (all days: 21 and 20); of 100 worst days 25 and 19.
4. **The hot state stopped paying.** Agitated and up over 30 days, the average coin's next 24 hours: +63, +105, +162 bps in 2022-24, then -19 and -26. Hot spells were short in the weak years (5, 4, 6 days at most, against 8 and 13), and the five days after a spell were down in 2022, 2025, 2026 and up in 2023-24. This says the year's direction again as much as it explains it.
5. **Nothing known at midnight tells well a right day from a wrong one.** The signals disagree as much on both (0.57, 0.56), say as much on both, and the moves are as large. One hint: wrong days follow a day already up (+0.27 usual moves against +0.06, 2.1 errors; one of 24 facts looked at, so luck gives one).
6. **On right days the move is made in the first 8 hours (42 % of it), on wrong days it is not (2 %)**, 3 errors. Put as a direct question this did not hold: the link does not fade after 8 hours. In 2023-24 it is there up to 48 hours; in the hard years it is small at 4 hours (+0.025, +0.023, +0.012, about 1 error each) and near zero after.
7. **Fewer, cheaper coins help the cost, not the sight.** Right and needed, of 100 bets, below.

| Mean of the 8 sayers | Coins | 2023-24: right / needed, net a dollar traded | 2022, 25, 26: right / needed, net |
|---|---|---|---|
| hold 4 h | 5 | 52.6 / 57.3, -4.2 bps | 51.3 / 56.3, -6.3 |
| | all | 52.6 / 59.2, -6.1 | 51.0 / 58.7, -8.7 |
| hold 8 h | 5 | 53.6 / 54.9, -1.5 | 50.9 / 53.5, -4.5 |
| | all | 53.1 / 55.6, -2.9 | 50.3 / 55.0, -7.3 |
| hold 24 h | 5 | 54.0 / 52.8, +3.0 | 51.2 / 51.8, -0.4 |
| | all | 54.9 / 54.0, +3.1 | 50.9 / 53.0, -5.0 |

The two factors for all signals together, 24 hours, 5 coins: -2 (22), -6 (15), +27 (17), +43 (23), -20 (18) bps a dollar traded, times 0.6 to 0.8 of the account traded a day = -0.01, -0.03, +0.17, +0.29, -0.15 % a day. With ways learned on the years before only: -0.06, +0.24, +0.11, -0.14 (2023 to 2026). Of 234 trade cells, 5 are over 0 by 2 errors, all in 2024; luck alone gives 5 at most.

8. **Being in only when agitated limits the worst days by being in less, not by avoiding them.** Asked by the study session. In 17 to 23 days of 100 one lives through 32, 32, 51, 22, 32 of 100 best days and 30, 19, 24, 19, 40 of 100 worst (2022 to 2026). The choice of days is good in 2023-24 only (1.5 and 2.7 errors). In 2022 and 2025 it is as luck; in 2026 the wrong way (-0.8), with the same deep fall as always holding, or deeper.

| Sum of the moves lived, % (deepest fall), no cost | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|
| always in | -97 (-115) | +95 (-46) | +95 (-61) | -29 (-71) | -8 (-53) |
| in when agitated | +9 (-41) | +65 (-12) | +90 (-26) | +22 (-21) | -35 (-67) |
| in when hot | +18 (-20) | +64 (-12) | +79 (-15) | -19 (-23) | -9 (-26) |
| in when up over 30 days | -26 (-38) | +77 (-32) | +41 (-55) | -41 (-52) | -41 (-50) |

   Being in because the market is up over 30 days was the wrong choice in 2025 and 2026: 19 and 32 of 100 best days lived, 38 and 64 of the worst (-1.8 and -2.2 errors).
9. **The order book: two details made mine blind.** `depth`'s figure is found again (-0.090, 3.9 errors, against its -0.089, 3.7). Below, next 24 hours, 2023-24. The spread used for the habit, spot or futures prices, and how the next move is scaled change nothing.

| Version | link (errors by `depth`'s blocks; by slides) |
|---|---|
| mine | -0.043 (-1.8; -1.5) |
| + its own level, not its rank among 180 days | -0.058 (-2.5; -2.1) |
| + the market's last moves (1 to 120 hours) taken out | -0.062 (-2.5; -1.9) |
| `depth`'s | -0.090 (-3.9; -2.9) |
| `depth`'s, the last moves learned on the past only (usable live) | -0.095 (-4.0; -3.1) |

   Why the last moves matter, measured: buyers' money is high just after a fall (link with the last hour's move -0.42, last 4 hours -0.28, last day 0). **In the years it had not read**, `depth`'s own version gives, at 24 hours, -0.070 (-1.5; -2.1) in 2025 but nothing in money (-1 bps after the most, +5 after the least; 2023-24: -33 and +29), and +0.015 (0.4) in 2026. At 120 hours it turns: -0.149 in 2023-24, +0.030 in 2025, +0.113 (3.0; 1.7) in 2026.

## Guesses that were wrong
- That wrong days are made by one sudden hour: 31 % of the day's swing against 29 %, and no more so in 2025-26.
- That the best days are the worst seen: 49 of 100 best days are missed, 61 of 100 worst.
- That what is said is gone after 8 hours.

## Facts, in the register's columns
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| R1 | What 20 signals say of the market's next move was seen in the years of rise, not in the hard ones | cells over 2 errors: 38 of 120 in 2023-24, 8 of 174 in 2022, 2025, 2026; luck gives about 5 and 7 | 2022 to 2026-08, 25 coins | guess: most of them say "agitated" or "the crowd is out", which pays when the market rises | 2022, 2025, 2026: about what luck gives | do not judge a market signal on 2023-24 alone | `rise/table.md` |
| R2 | Four signals keep one sign at 4 hours in all five years: model, agitation, coins just fallen; the crowd against | links +0.05 (6.1), +0.04 (4.0), +0.03 (3.4), -0.04 (3.3 errors) | same | - | 2025-26: 1.6, 0.5, 2.2, 1.7 errors then 0.8, 0.1, 0.3, 0.8; none pays its cost at 4 hours | timing of an order that must be sent anyway | `rise/table.md` |
| R3 | The best days come out of agitation, the worst days out of any weather | agitated before: 34 of 100 best, 25 worst, 21 of all; calm: 10, 19, 20 | same, 1,703 days | - | the same signals see fewer worst days: 61 of 100 missed, 49 of the best | staying out in calm costs few best days; it does not avoid the worst | `rise/days.md` |
| R4 | The hot state (agitated and up over 30 days), on the market as a whole, stopped paying in 2025 | next 24 h: +63, +105, +162, -19, -26 bps; 23 to 58 days a year | same | guess: spells last 4 to 6 days at most in the weak years, 8 and 13 in the good ones, and are followed by falls | 2025-26 | qualifies A12, whose coin-by-coin version is still a little above 0 there | `rise/wrong.md` |
| R5 | A day's common move does not carry over to the next, in any year | link of a day with the next: +0.02, -0.06, +0.05, -0.04, -0.01 (error 0.05) | same | - | a week: also within error | following the last day's market move is no signal | `rise/wrong.md` |
| R6 | A market call needs to be right 52 days in 100 at 24 hours, 56 to 57 at 4 hours, on the 5 cheapest coins for their moves; ours are right 51 in hard years | table above | same; coins chosen from the year before | measured: cost and the size of the moves | on all 25: 53 to 54 and 59 | the mark any market signal has to beat | `rise/trade.md` |
| R7 | Twenty market signals are about ten | takers and agitation 0.82, breadth and the 5-day move 0.78 | same | - | - | do not count takers beside agitation as a second proof | `rise/days.md` |
| R8 | Being in only when agitated lives through as many worst days as its share of days, or more, in the hard years | days in 21, 17, 21 of 100; best lived 32, 22, 32; worst 30, 19, 40 (2022, 2025, 2026); 2023-24: 32 and 51 against 19 and 24 | same | measured: agitated days are larger both ways (swing 1.6, 1.15, 1.9 times the others) | 2026: -35 % lived against -8 % always in | it lowers the time at risk, it is no shield; a limit on worst days must come from size | `rise/limit.md` |
| R9 | A2 (more buyers' money near the price comes before a fall) is found again in 2023-24, usable live, and does not hold in 2025-26 | 24 h: -0.095 (4.0) in 2023-24 with a past-only rule; 2025 -0.072 (1.5) and 0 to +6 bps in money; 2026 +0.013 (0.3) | 25 coins, Binance futures | measured: the last 1 to 4 hours' move hides it (link -0.42, -0.28); why it comes before a fall: unknown | 2025-26; at 120 hours the sign turns in 2026 | use its level and take the last moves out; do not count on it alone | `rise/book_two.md` |

## Checks
- No leak: every source spoiled after 2024-06-30, the 20 signals and `hot` do not move before it (largest difference 0.0); 20 of 20 move after.
- One trade cell counted again by a plain loop: 125 bets, 59 right, +43.1 bps, the same as `trade.py`.

## Limits
- The four signals of fact R2 were noticed on the same years as they were traded on: their gains are too kind. The ways of the signals come from the other years, later ones included, but for `together, past`.
- The 5 coins come from our 25 only: SOL, UNI and LINK, among the best for their cost, are not in. 2022's choice uses 2022's costs.
- Each bet pays its full cost, even when the next goes the same way: a little too hard at 4 and 8 hours. Funding is Binance's. Prices are Binance spot's hourly closes, not Kraken's.
- The order book starts in 2023; the large accounts' share is thin in 2022; fear is one figure a day; the `book` of the first table is the weaker version (point 9); its row there is not a test of A2.
- The five days after a hot spell can overlap from one spell to the next.
- Looked at, in all: 294 cells by year in the first table, about 540 in days.md and wrong.md, 25 stretches, 234 trades, 30 in `limit.md`, 195 in `book_two.md`.
- `book_two.md`: futures prices are taken at H, not a minute later as `depth` does; 43 coin-months have no file (coins not yet listed).
