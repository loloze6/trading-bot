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
