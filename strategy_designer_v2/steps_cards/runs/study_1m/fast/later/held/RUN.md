# Bitcoin held, the others sold (asked by the study session, 2026-12-24, 11:42 Paris)
From fact F1: the middle coin falls behind BTC every year. **The trap to show: one sells the AVERAGE coin, not the middle one, and a few coins that double eat the gain.**

## Written before any result of a book
**Known already, so 2022 to 2026 on the 60 most traded coins is the place it was FOUND, no proof:** the average coin less BTC, by month, no cost: -4.6, -2.0, -2.7, -7.5, -3.4 % a month in 2022 to 2026.
**The book.** Account 1. Held: BTC, 1. Sold: the other coins of the list, equal parts, 1 in all. At each renewal (first day of the month, or quarter) both sides go back to these sizes; between, quantities do not move. A coin that stops is closed at its last price. Prices: Binance's perpetuals, daily closes; the list and the sizes are decided and filled at the last close before the renewal; one day late shown beside.
**List:** the 60 most traded dollar perpetuals over the 90 days before, listed 90 days, dead ones in (as `time_coins.py`), the 4 final coins never.
**Cost, each side of each trade, bps:** BTC 5.2, ETH 5.5; the 12 most traded 9.5; places 13 to 60, 15; beyond, 25; all of it x 1.6 in 2022 and before, x 1.4 in 2023 (as `spread/` measured). **Funding:** Binance's own, each day, on both sides: a short receives a positive rate and pays a negative one.
**8 versions, no other:**
| | Held | Sold | Renewed |
|---|---|---|---|
| **1 (the plain one, read first)** | BTC, equal money | the 59 others | month |
| 2 | same | same | quarter |
| 3 | BTC, equal risk: its size = swing of the sold side over swing of BTC, 90 days before, at most 2 | the 59 | month |
| 4 | BTC, equal money | the third that swung most over the 90 days before | month |
| 5 | as 1 | each short closed at the close of the day its coin stands 50 % or more above its price at renewal, back at the next renewal | month |
| 6 | as 1 | each short that has grown past 1.5 times its starting size is cut back to its starting size | month |
| 7 | ETH, equal money | the others without ETH and BTC | month |
| 8 | as 4 | closed as in 5 | month |

**The judges, not used to find it:** (J1) coins in places 101 to 160 of the same ranking at each date (at least 15 of them): looked at only inside the yearly check of 100 (places to 100). Never "coins that were never in the 60": that would use the future. (J2) 2018 to 2021, spot closes, the 60 most traded on spot, at least 8; funding unknown then: BTC pays 0.0237 % a day, shorts receive nothing; many could not be sold short: a paper figure. (K) beside: only coins of the 60 whose Kraken contract was open that day (contracts Kraken removed since are missing).
**It stands only if** version 1 has t of 2.9 or more on 2022 to 2026-08 (8 versions), is above 0 in 4 years of 5, still earns one day late and at double cost, AND earns after costs on J1 and on J2. If only another version does, that is said, with "one of 8".
**Shown for each:** each year apart, Sharpe with error (30-day blocks), worst fall, months by what the average sold coin did (falls over 5 %, flat, rises over 5 %), link with the bot and a quarter of the risk beside it, what coins that doubled inside a period cost, funding and cost apart, gain a dollar traded and dollars traded a day (rule 21), the worst single coin.
**Expected (guesses):** version 1 Sharpe 0.7 to 1.2, weak in 2023, link with the bot near 0 or below; the coins that double cost about a third of the gain; closing them helps little because it also buys back at the top; the restless third earns more and swings more; J1 good but dearer; J2 weaker, 2021 bad.
**Why this can't leak:** list, swing and size use days before the renewal; stops act at a close on that close's price; funding is that day's own; nothing after 2026-08-31 is read.
