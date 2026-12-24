# Dig 6, `outside`: what happens outside crypto

An observation (BRIEFS.md rules 19 to 21), 2022-01 to 2026-08, our 25 coins, each year apart; 2018 to 2021 used as years where a finding had not been seen. **2022-26 proves nothing alone.** No rule is proposed. No day after 2026-08-31 was kept.

**In plain words.** The coins move with the US stock index at the same hour, in every year, and neither goes first. The index explains most of 2022's fall. It does not explain 2025's and 2026's: the index rose and the coins fell. One small thing repeats, also on years where it had not been seen: coins rise in the hour after the US market's close (17:00 to 18:00 New York, 23:00 to 24:00 Paris), by about 8 bps, half of what a trade costs.

| Script (definitions, guesses and marks in its header, written before its results) | What it gives |
|---|---|
| `fetch.py` | the data; `clock`: the test of the hours |
| `observe.py` | `table.md`: hours, tie, who is first, week-ends, announced figures |
| `night.py` | `night.md`: two findings put to years and coins where they had not been seen |
| `hour.py` | `hour.md`: the hour after the close, taken apart |
| `four.py` | `four.md`: rise's four signals on 2018 to 2021 |
| `kraken.py` | `kraken.md`: the hour after the close on Kraken's mark, by the minute, and the bot's orders near it |
| `money.py` | `money.md`: money coming into crypto |

## The clock, tested before any table
- 2025-04-09, tariffs paused at 13:18 New York: the S&P +6.7 % and the coins +8.1 % in the same hour, the one that must move.
- Coins against the S&P at shifts of -3 to +3 hours: 0.39 in winter and 0.48 in summer at shift 0, at most 0.08 elsewhere.
- Binance's euro against the dollar index: 0.89 at shift 0, at most 0.04 elsewhere. Inflation figures: the coins' half hour that starts at the figure moves 189 bps, the one before 48.

## What was found
1. **The hard years' falls do not come at one hour.** No block of the day in 2022, 2025 or 2026 is beyond what luck gives for the largest of eight (95 of 100: 98, 76, 41 %). 2022: midday -78 % (2.3 errors) and Asia -46 %. 2025: Asia -36, week-ends -26, midday -24 %. My guess, the opening and the hour of the figures, was wrong: +22 and -6 % in 2022, -8 and +9 in 2025.
2. **The swing comes in New York's day.** From 08:00 to 17:00 on weekdays, 27 % of the time, 33 to 41 % of the swing.
3. **The tie with the index is there every year and did not grow.** Session, day by day: 0.64, 0.44, 0.46, 0.54, 0.43. By the hour the S&P explains 18 % (2025) and 23 % (2026) of the coins' swing; notes, gold, oil and the dollar add 4 and 2.
4. **2022's fall was the index's; 2025's and 2026's were not.**

| Sum of the moves, % | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|
| the index | -19 | +21 | +23 | +18 | +11 |
| the coins | -95 | +99 | +100 | -27 | -15 |
| the coins without the index's part | -19 | +69 | +28 | -61 | -45 |

5. **Nobody moves first.** Hourly, 2025-26, seven markets, 1, 4 and 24 hours, both ways: 84 cells, 9 at 2 errors or more, where luck gives 4. Only one reaches 2 errors in both years: the S&P's last 24 hours come before the coins' next 24 the OTHER way (-0.10 and -0.15, 2.2 and 2.0 errors). Point 6 is the same thing over all years, and it did not stand.
6. **The night turned back: refuted.** The index's move while closed was followed by the coins the other way in the session, in all five years (-0.11 to -0.15). On 2018-21 the link is -0.019 (0.5): the mark written before asked for 2 errors. It is 2022's (-0.256); traded, 2022 gives +33 bps a dollar, 2023, 2024 and 2026 are under 0.
7. **The hour after the close: it stood.** Monday to Thursday, 17:00 to 18:00 New York, average coin. The mark, 2 errors on 2018-21, was written before.

| | 2018-21 (not seen before) | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|---|
| bps a day (errors) | +7.8 (2.6) | +2.8 (0.5) | -3.3 (0.5) | +15.9 (3.2) | +14.5 (2.5) | +7.6 (1.2) |

   - It follows New York's clock, not UTC's: +6.3 at 21-22 UTC in summer (2.7) and -1.6 in winter; +10.3 at 22-23 UTC in winter (2.9) and +0.8 in summer.
   - It is the best of 24 hours in 2022-26 and the third in 2018-21. The other hours do not repeat: link between the two periods -0.37 without it.
   - 25 coins of 25 are over 0 in 2022-26, 19 of 20 in 2018-21. Not a few days: +8.5 without the 20 best and 20 worst. Without the 20 best only, +4.5 (2.4).
   - It is the hour when US futures rest. Why it rises: unknown; a guess is that those who sell in US hours have left.
   - **It does not pay by itself.** BTC 5.9 bps against 10.4 of cost in and out, ETH 7.9 against 11.0; in 2025-26 a few coins pass a little (ADA 13.0 against 12.4, DOGE 14.0 against 12.4). As timing: a buyer who must buy that evening saves about 8 bps by buying before 17:00 rather than after 18:00; a seller, the reverse.
8. **Week-ends.** The coins' week-end move goes with the index's jump at the reopening in four years of five (0.57 to 0.63; 2023 none). After it, nothing keeps one sign beyond error in every year.
9. **Announced figures.** Large, short and without a way: the hour and a half from inflation was 6 % of 2022's swing in 0.2 % of the time, then 2, 1, 1, 0 %. The 24 hours from it: -18, +15, +22, +22, +14 % (under 1.8 errors each).

10. **The four signals of rise R2, put to 2018-21, next 4 hours.** Marks written before: the same sign, 2 errors, 3 years of 4.

| Signal | 2018 | 2019 | 2020 | 2021 | joined (errors) | mark |
|---|---|---|---|---|---|---|
| agitation | -0.013 | +0.021 | +0.040 | +0.056 | +0.031 (2.5) | passes |
| coins just fallen | -0.017 | -0.022 | +0.006 | +0.066 | +0.014 (1.3) | fails: 2021 only |
| the crowd, against (BTC's accounts only, about a year) | | | | -0.055 | -0.050 (2.9) | passes |
| model (built on these years: no mark) | +0.071 | +0.115 | +0.125 | +0.094 | +0.104 (10.8) | - |

   In money agitation is nothing: +1 bp after its highest fifth. The crowd: -24 bps after its highest fifth.
11. **The hour after the close is the same on Kraken's mark.** +6.7 bps (2.5) against Binance's +6.6 on the same days, 25 coins of 25 over 0. By the minute it is a slope, not a jump: 40 minutes of 60 are over 0, the largest gives 1 bp. Five minutes late, BTC keeps 3.7 of 4.9. The rise begins about 16:20 (from 16:00 to 18:00: +10.8, 3.0 errors) and stops at 18:00.
    **The bot has nothing to win there.** From 2022-03 to 2024-12, 0.5 % of its dollars were sent in the hour from 17:00 New York and 0.5 % in the next, Monday to Thursday; 72 % are sent at 00:00 and 01:00 UTC. Its buys of 00:00 UTC put at 17:00 New York would have cost 27 bps more, not less (2.7 errors): it buys after the price came down.
12. **Money coming into crypto does not part the good years from the weak ones.** 2025 took in as much as 2024, and the coins fell.

| | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|
| middle coin of ours, % | -78 | +98 | +47 | -63 | -23 |
| dollars held as stablecoins, change, bn $ | -25 | -7 | +72 | +100 | -4 |
| into the US bitcoin and ether funds, bn $ | - | - | 38 | 31 | -1 |
| traded a day on Binance, our coins, spot, bn $ | 5.7 | 4.0 | 5.7 | 5.8 | 2.8 |
| dollars held for each dollar perpetual of Binance, January, bn $ | 1.3 | 1.0 | 0.6 | 0.6 | 0.5 |
| open contracts counted in coins, change, % | +91 | -11 | +6 | +30 | +20 |

   - 2023, the best year, began with money leaving: dollars held fell in each of its first three quarters.
   - **Known at the time, it said nothing.** Last 30 days' growth against the average coin's next 30: dollars held -0.12 in 2018-21 and +0.03 in 2022-26; traded -0.01, -0.03; on chains -0.10, -0.12; all within 1 error. The three marks fail.
   - **The money follows the price.** Funds: the price's last week goes with the same week's flow (+0.46, 5.8 errors) and with the NEXT week's (+0.30, 3.6); the flow with the next week's price: 0.00. Dollars traded on chains: +0.45 (4.1) after the price.
   - One line parts all three hard years from both good ones: contracts counted in coins grew in 2022, 2025, 2026 and hardly in 2023-24. With 11 lines looked at, luck does this easily; as a sign beforehand it gives +0.06 (0.5). A lead for a description (more and more coins bet as prices fall), no more.

## Facts, in the register's columns
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| O1 | Coins rise in the hour after the US market's close, 17:00 to 18:00 New York, Monday to Thursday | +7.6 bps (3.9 errors); 2018-21, not seen before: +7.8 (2.6); 2022-26: +7.5 (2.9) | 2018 to 2026-08; 25 of 25 coins over 0 in 2022-26 | when: measured (New York's clock); why: guess, the day's sellers have left | 2018 and 2023 under 0; half of the cost of a trade | timing of orders sent anyway: buy before 17:00, sell after 18:00 New York | `outside/hour.md` |
| O2 | 2022's fall was the stock index's; 2025's and 2026's were the coins' own | without the index's part: -19 of -95 % in 2022; -61 of -27 in 2025, -45 of -15 in 2026 | 2022 to 2026-08, 25 coins, SPY | measured, with one ratio a year | same-hour tie, not a forecast | the two kinds of hard years differ: a guard on the index would have served 2022 only | `outside/table.md` |
| O3 | The index and the coins move together and neither goes first, from 1 hour to 24 | same hour 0.42 and 0.48; one before the other: at most 0.03 at 1 hour | 2025-26 by the hour; by half day 2022-26 | - | under an hour not looked at: no free index bars | no outside market is a signal at these lengths | `outside/table.md` |
| O4 | The tie with the index did not grow | session 0.64, 0.44, 0.46, 0.54, 0.43; ratio 1.3 to 2.0 | 2022 to 2026-08 | - | - | "crypto now follows stocks" is not what is seen | `outside/table.md` |
| O5 | The hard years' falls come at no hour in particular | no block beyond the largest luck gives | 2022, 2025, 2026 | - | - | staying out at fixed hours avoids nothing | `outside/table.md` |
| O6 | Coins turning back the index's night: an accident of 2022 | 2022-26 -0.118 (3.8); 2018-21 -0.019 (0.5) | 2018 to 2026-08; same on 14 other coins | - | outside 2022 | closed; five years of one sign, all looked at together, were not a proof | `outside/night.md` |
| O7 | Of rise's four signals at 4 hours, two hold on the old years: agitation and the crowd (against); "coins just fallen" does not | +0.031 (2.5), -0.050 (2.9), +0.014 (1.3) | 2018-21; the crowd: BTC's accounts, about a year | - | agitation gives +1 bp in money; the crowd's old years are one coin and one kind of market | the crowd is the best attested of the four: one sign in 2021 to 2026 | `outside/four.md` |
| O8 | O1 holds on Kraken's mark and is a slope of an hour and a half, not a jump | +6.7 bps (2.5), Binance +6.6 on the same days; 16:00 to 18:00 +10.8 (3.0) | 2022-03 to 2026-08, 25 of 25 coins | - | the bot sends 0.5 % of its dollars in that hour | nothing for the bot as it is; closed | `outside/kraken.md` |
| O9 | Money coming into crypto does not part 2023-24 from 2025-26 | stablecoins +72 and +100 bn $ in 2024 and 2025, funds 38 and 31; the middle coin +47 and -63 % | 2022 to 2026-08 | guess: the money went to bitcoin and to new coins (F1) | 2026: money stopped too | "money is coming in" is no reason to hold our coins | `outside/money.md` |
| O10 | The money follows the price, it does not lead | funds: next week's flow after the price +0.30 (3.6), next week's price after the flow 0.00; stablecoins, dollars traded: 30 days ahead within 1 error, 2018-21 and 2022-26 | 2018 to 2026-08; funds from 2024 | measured: order in time | funds' 5 days against the next 30 days less BTC +0.19 (2.2): seen once, no old years to test it | do not buy a flow as a signal | `outside/money.md` |

## Limits
- The stablecoins' and the chains' histories are rebuilt by their site: what was on the page on a given day is not on file. Funds are counted from two days after, a little late.
- The bot's orders are the replay's (`delay/`), to 2024-12 only.
- Looked at: 293 cells in `table.md`, about 200 in `night.md`, about 180 in `hour.md`. O1 was picked among 8 blocks and 24 hours on 2022-26; its proof is 2018-21, one of two marks tested there. Then three marks in `four.md` (two pass) and three in `money.md` (none).
- Prices are Binance spot's closes, not Kraken's, but for `kraken.md`.
- Yahoo keeps 730 days by the hour: 2022-24 are seen by half days only. The S&P's part is taken out with one ratio a year, learned on that year.
- 35 % of 2025's swing lies in the week-end block, which begins on Friday at 17:00 New York: the crash of 2025-10-10 is in it.
- SPY's opens and closes are without dividends (about 1.3 % a year).
