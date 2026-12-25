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
