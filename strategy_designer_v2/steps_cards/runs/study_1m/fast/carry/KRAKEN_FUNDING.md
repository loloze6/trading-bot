# The bot's funding at Kraken's own rates (asked by the study session, 2026-12-25, 20:07 Paris)
Our figures charge funding from `local_data/krakenfutures_<COIN>USD_funding_1h.csv`: Kraken's own rates from 2025-12-10 only, Binance's before. Kraken's public export gives its own since 2022-03-22. What does it change?

## Written before any figure of the bot
**The unit of the 4-hour rows (to 2022-09-29 12:00): per hour, settled before this count.** Kraken's older contract PI_XBTUSD and PI_ETHUSD, same file format, same 4-hour rows since 2018: read per hour, their funding is 0.90 and 0.83 of Binance's (days weighted by size, to 2022-09-28); read per row, 0.22 and 0.21. In 2020 and 2021 bitcoin gave 6.7 and 21.0 % a year per hour, 1.7 and 5.3 per row, Binance 17.2 and 30.6.
 Kraken's page also defines the rate as "standardised to a per-hour basis". No notice of the change itself was found. The other reading is shown beside.
**The count.** Funding of a coin and day = position at the close before (all strategies added up, as one account holds it) x the day's rates; a long pays a positive rate, a short receives it. Change = the same with Kraken's rates less the same with the file's. A coin before its Kraken perpetual keeps the file's rate: its change is 0. Nothing else moves (prices, costs, positions).
- **v8 and v28**, live size (each coin its own scalar, the correlation factor), the bot's 24 coins, 2022-01 to 2026-08: `later/two/tables/days_*.csv.gz`, the days under finding 74 for 2022-24; for 2025-26 finding 74 used the checker's own run: counted a second time, hour by hour, on its `two_positions.csv.gz`.
- **The replay** (`bot_positions_from_2022.csv.gz`), at 9.47 (20 % planned worst fall) as quoted elsewhere.
- By year, longs and shorts apart, points of the account a year; then the quoted figures, first and now.
**Known when writing:** the average positions (v8: longs 9, 25, 21, 15, 20 % of the account in 2022 to 2026, shorts 4, 6, 3, 5, 6) and BTC's and ETH's rates of both places. Not known: any other coin's.
**Expected, points of the account a year, v8:** 2022 +0.5 (longs +1, shorts -0.5), 2023 -0.3, 2024 -0.7, 2025 -0.1, 2026 0; v28 within 0.3 of v8. So the quoted "+23.8 % a year" moves by 0.1 to 0.4, its euros by 1 to 4 for an error of 111; no verdict, no order between v8 and v28 changes.
**Why this can't leak:** a cost laid on finished positions; nothing after 2026-08-31; the 4 final coins are not opened.

# Result (2026-12-25, 20:20 Paris): the levels hardly move, no verdict changes; one quoted figure moves by three tenths
| Points of the account a year, Kraken's own less what we charged | 2022 | 2023 | 2024 | 2025 | 2026 | 2022-26 |
|---|---|---|---|---|---|---|
| **v8, live size** | +0.65 | -0.38 | **-1.54** | +0.27 | 0 | **-0.21** |
| of it longs | +1.01 | -0.10 | -1.44 | +0.39 | 0 | -0.03 |
| of it shorts | -0.36 | -0.27 | -0.10 | -0.12 | 0 | -0.19 |
| **v28, live size** | +0.66 | -0.36 | -1.34 | +0.49 | 0 | -0.12 |
| The replay, at 9.47 | +1.99 | -0.52 | -1.67 | +0.78 | 0 | +0.12 |
| If the 4-hour rows were per 4 hours: v8, v28, replay | +0.34, +0.21, +0.42 | same | same | same | same | -0.28, -0.21, -0.21 |

**The whole funding bill at Kraken's own rates:** v8 -1.5 points a year (longs -1.24, shorts -0.24), v28 -1.2, the replay -1.3. It was -1.3, -1.1 and -1.4.

| Quoted figure | First | Now |
|---|---|---|
| Finding 74, v8, % a year 2022-26; 2025-26 | +23.8; -1.5 | **+23.5; -1.3** |
| v28 | +34.0; +7.4 | +33.8; +7.7 |
| v8, euros a year on 1,000, by year | 20, 487, 563, -9, -3 | 26, 483, 548, -6, -3 |
| v28 | 240, 347, 717, 198, -84 | 247, 343, 704, 203, -84 |
| Both, 2022-26 (error 111, 127) | +227, +310 | +225, +309 |
| The replay's Sharpe 2022-26; 2022; 2024 | 1.77; 1.56; 3.01 | 1.77; 1.63; 2.96 |
- **More than the last digit: yes for v8's +23.8 (three tenths) and for 2024 (-15 euros); all far inside their errors.** v28 less v8 at equal swing (+55, error 52) moves by about +1.
- Expected for v8: +0.5, -0.3, -0.7, -0.1, 0. 2024 is twice what I wrote, 2025 has the other sign.
- **Why so little, when rates differ by 9 points in 2022:** the bot held 9 % of the account long and 4 % short that year, and 49 of 100 coin-hours came before the coin's Kraken perpetual existed. A long of the average coin was paid 11 % a year on Kraken, 2 by the rates we charged; in 2024 it paid 15 for 12.
- **2025-12-10 on: nothing changes**, our file already held Kraken's own rates (same figures to the last digit). So nothing measured on the live period or on 2026 moves.

**Who charges funding at all** (their code searched for the word):
| Figures | Funding |
|---|---|
| Finding 74 (and 70, 71), the replay's `bot_daily.csv.gz` and what is drawn from it, everything through `fast.py` | by coin and day, on the file corrected here |
| `pull/race.py`, `pull/whole.py` ("own costs") | a fixed 2.37 bps a day on longs, nothing for shorts: 8.7 % a year, where Kraken's own is 0.7 on average from 2022: too dear for a long |
| Steps 5 and 6, `combine` (test 3, v8's final test, findings 82 and 83) | **none.** At live size it would take about 1.5 points a year from v8 |

**Where it could matter more:** a book that is mostly SHORT of the smaller coins in 2022 or 2025 on Kraken. For each 100 dollars held short of the average coin, 9 dollars a year more were paid in 2022 than we charge, and 3 in 2025. Studies that say "Binance's prices and funding" (`later/held`, `positions`) are right as they are, for Binance.
Neither v8 nor v28 reads funding to decide: only the charge is concerned.

**Checks:** the export and our file on the hours where both are Kraken's: no gap. Rates one hour later: within 0.02 a year. 2025 and 2026 counted hour by hour on the checker's own run: v8 +0.28 and 0 (for +0.27, 0), v28 +0.43 and 0 (for +0.49, 0).
**Not covered:** the "now" of finding 74 is its old figure moved by the change, not its program run again; ideas that READ funding were tested on the stand-in before 2025-12-10, not looked at here.
**Proposed, not done (shared data):** put Kraken's export in place of the stand-in in `local_data/krakenfutures_*_funding_1h.csv` from each coin's first day. It changes what a strategy reading funding would see, so it needs the operator's go.
Files: `bot_funding.py`, `tables/bot_funding.json`, `tables/bot_funding.md`.
