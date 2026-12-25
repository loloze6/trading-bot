# The two holes left, and months as a horizon (asked by the study session, 25 December 2026, 16:31 Paris)
An observation: three plain forms, one each. No portfolio, no rule.

# Written before any value is downloaded or read
**Why these.** Of 2,160 plans, none read the chain or value, 18 were held for months (`hard_years/`). Market-wide money (stablecoins, dollars moved on chains) was read by `outside/`: nothing.

| | (a) Use of the coin's own chain | (b) Price against what holders paid | (c) Months |
|---|---|---|---|
| **Reason** | A chain used by more people is worth more; use is seen on the chain before it is in the price | Holders far in gain sell, holders at a loss have stopped selling: the coin with the smaller gain does better | Money moves slowly between coins: who led for a year goes on leading; the last month is left out, it tends to come back |
| **Sign** | active addresses of the last 30 days over the 90 days before them, in logs | market value over realised value, in logs, as it is | the coin's gain over the last 12 months, less the last one |
| **Coins** | BTC LTC XRP DOGE ETH BCH ADA TRX ALGO DOT (to 2022-06) CRV AAVE LDO XLM LINK UNI | the same less TRX | the 25 most traded on Binance on the day, dead ones in, listed 13 months (`cross_section_wide.ok`: no dollars, gold, wrapped) |
| **Held** | 28 days, a quarter renewed each Monday | the same | 3 months, a third renewed each first of the month |

ICP, CVX, QNT and MANA are never asked for nor read.
**The book, same for the three.** At the renewal, coins ranked by the sign; the weight goes with the rank, half the account long, half short, 8 coins at least. Decided at a close, held from that close. Costs: ours by coin and year (`spread/by_coin.csv`, before 2022 as 2022, a coin absent pays the dearest of its year); funding apart, not counted. *Market out:* less b times the average coin of the same list, b over the 365 days before. Prices: Binance's daily closes, 2017-08 to 2026-08-31.
**Which way:** the side (high sign bought, or sold) is the one that earned before costs to 2021-12-31. The reason says high bought in (a) and (c), low bought in (b). If the years to 2021 say the contrary, the side of the years is taken and the reason is said refuted.
**Read once:** 2022-01 to 2026-08-31; 2022, 2025, 2026 first. Bps a day on the account, bps a dollar traded, share of the account traded a day.
**Chance:** checker C's draw on the book's day: its share of the market and its costs kept, the rest's average put to 0, months drawn again, 10,000 times.
**MARK, each:** (i) 2022, 2025 and 2026 together, net, market out: a draw as good comes less than 1 time in 120 (1 in 40, three variants); (ii) 2022-26 net, market out, 2 errors above 0; (iii) decided one day later, still above 0 in (i). All three. If one meets it: I stop and write to the study session.
**What it could see:** 2.7 hard years: a Sharpe of about 1.5 is needed to pass (i). Less than that will look like nothing: a "no" here is "not large", never "nothing".

**Why this can't leak.**
- *Days:* a value of day D is used from the close of D + 2, two full days after D ended (published about D + 1, 02:00 UTC).
- *What can be rebuilt:* the blocks do not change, so a count of addresses on BTC, LTC, BCH, DOGE, ETH is what it was unless the site changes its way of counting; for the tokens and the account chains (XRP, ADA, TRX, ALGO, DOT, XLM) more hangs on its method. The realised value hangs on the site's price history and method besides. The site corrects without keeping the old versions (it did on 2026-09-17), and serves "flash" values. **So the series cannot be shown as they were known: whatever (a) and (b) give is a ceiling.** A correction of level touches (b) coin by coin; (a), a ratio of the coin to itself, only while the correction crosses its 120 days.
- *Which coins the site covers free* was decided by the site later: big coins that lasted. This favours nothing long against short in particular, but no dead coin is in (a) and (b).
- (c) reads closes only; the list of a day uses the 30 days before.
- Files are cut at 2026-08-31 when asked for.

**Expected.** (a) to 2021 +3 bps a day, 1 error; after, 0 to 1 bp before costs, under 0 net: no. (b) to 2021 high bought (the reason refuted: it follows the price); after, nothing: no. (c) to 2021 +5 bps, 1 to 1.5 errors; after, under 0 in 2022 and 2025: no. Traded: 3 to 5 % of the account a day in (a), 1 to 2 in (b), 2 in (c).
**Variants:** 3. Free data, client name "research-client", nothing private sent.

# What came (25 December, 16:34 Paris; read once, after the sides were committed, ee7b9c330ab; `holes.py`, `tables/`)
**None of the three meets its mark. The use of the chain: nothing. Months: under 0. The price against what holders paid: a little above 0 before and after, 1.1 errors each time, not told from luck.**
The leak test holds (prices after a date changed: nothing before it moves).

Net of our costs, market out, bps a day on an account of 1 (error):
| | (a) Use of the chain | (b) Price against holders' cost | (c) Twelve months less one |
|---|---|---|---|
| Side, from the years to 2021 | **low bought: the reason refuted** | low bought, as the reason says | high bought, as the reason says |
| To 2021 | +1.6 (5.6) | +5.5 (5.1) | +2.0 (2.9) |
| **2022** | +5.6 (4.8) | +5.0 (4.1) | -7.1 (8.1) |
| **2025** | -1.0 (3.8) | -2.3 (3.5) | -1.0 (2.3) |
| **2026** | -1.1 (4.2) | +2.2 (5.8) | +2.1 (4.4) |
| **The three hard years** | **+1.5 (2.6)** | **+1.6 (2.5)** | **-2.5 (3.4)** |
| No-skill draws as good; asked under 0.8 of 100 | 22 | 25 | 77 |
| Its line, 1 draw in 120 | +6.0 | +6.0 | +6.5 |
| 2023; 2024 | -3.3; -6.2 | +1.2; +6.5 | -7.9; -3.0 |
| 2022 to August 2026 | -1.2 (2.3) | +2.5 (2.3) | -3.8 (2.6) |
| Before costs | -0.7 | +2.7 | -3.5 |
| **Share of the account traded a day** | 3.5 % | 1.3 % | 1.3 % |
| **Gain before costs a dollar traded; its cost, bps** | -21; 13 | +206; 13 | -279; 18 |
| A day late, hard years | +1.8 | +1.6 | -2.7 |
| Marks (i), (ii), (iii) | no, no, yes | no, no, yes | no, no, no |

- **(a) closed.** Its side is the contrary of its reason, at 0.4 error; it earned in 2022 alone and lost in the four other years. The sign says nothing here.
- **(b) is the only one above 0 in both periods:** seven years of the eight (2025 is not), each inside its error. At its Sharpe of 0.5 since 2022 it would take about 15 years to reach 2 errors. It is also the one whose history the site can rebuild most: **a ceiling.** Whether it is more than "buy what fell most over a long time" was not looked at. Not a candidate, no further form tried.
- **(c) closed.** It earned in 2021 alone to 2021, and since then in 2026 alone.
- Costs are not what stops them: 0.2 to 0.5 bps a day. There is no gain to pay for.

**What a "no" says here:** only a large effect could pass (a Sharpe of about 1.5 on 2.7 hard years). These three are not large. A small one, like (b)'s, cannot be told with the years there are.

**Against what I expected.** Right: three times no; (c) above 0 to 2021 under 1.5 errors, under 0 in 2022 and 2025. Wrong: (a) low bought, not high; (b) low bought to 2021, where I had written that the reason would be refuted, and above 0 since; (b) and (c) trade less than I wrote, 1.3 %.
**Limits:** XLM, LINK and UNI pay the dearest coin's cost, having no line in the cost file (against them); between two renewals the small trades that keep the weights are not charged (for them); no funding; coins sold short that could not always be borrowed or traded as a perpetual, in (c) above all; (a) and (b) hold 11 to 16 coins, all alive today.
**Coins read:** (a) and (b) as listed at the top. (c): 183 coins that were at some month's end among the 25 most traded, dead ones in, named in `tables/coins_c.txt`. ICP, CVX, QNT and MANA: not asked of the site, taken out of the price table before any use.
**Variants:** 3, each read once.

**Added the same night:** the price table joins the LUNA that collapsed in May 2022 and the new coin given its name on the 31st; (c) could rank the new one by the old one's year. With the new one left out: hard years -1.9 (3.0) instead of -2.5 (3.4), 2022 to August 2026 -3.4 (2.4) instead of -3.8 (2.6). Same answer. (a) and (b) do not hold it.

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **A chain used more does not lead its coin** | high less low: under 0 to 2021 (0.4 error), low bought since 2022 -1.2 bps a day (2.3) | 2019 to 2026-08, 16 coins, held 28 days | - | a large effect only could be seen | closes the hole | `holes/` |
| **Coins cheap against what their holders paid did a little better, not told from luck** | +5.5 bps a day (5.1) to 2021, +2.5 (2.3) since; hard years +1.6 (2.5) | the same, 15 coins | guess: holders at a loss have stopped selling | 2025; the history is rebuilt by the site: a ceiling | record the series daily from now if it is ever to be judged | `holes/` |
| **The year's leaders do not go on leading for months** | since 2022 -3.8 bps a day (2.6); 2022 -7.1 | 2019 to 2026-08, 25 most traded, dead in | - | 2026 +2.1 (4.4) | closes months for this form | `holes/` |

## Next question
The table of holes is now filled, by this study or by the workflow, with one plain form at least for each kind, and none carries the hard years. **So the question turns from "which signal" to "how much is there to win at all": in 2022 and 2025-26, what did the best possible holder of these coins earn after costs at each speed (hours, days, weeks), and what share of it must one guess right to pay the bot's cost?** If the needed share is far above what any signal here ever showed, the honest answer for hard years is a smaller size, not another idea.
