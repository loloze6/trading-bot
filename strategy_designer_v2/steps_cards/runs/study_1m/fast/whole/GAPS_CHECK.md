# Check of the short price files (own code, `gaps_check.py`; 2026-12-25). It HOLDS
Kraken's public trades, every page, trade numbers following one another without a hole; my figures were out before `gaps.py` was read. Nothing in `trading-bot/` written. UTC.
| file | missing in ours | traded on Kraken |
|---|---|---|
| XRP 1h | 49 hours: 2022-05-10 23:00 to 05-12 23:00 | in all 49 |
| XRP 1d | 2022-05-11, 05-12 | yes |
| BTC 1h | ONE hour: 2024-03-31 23:00 | yes |
| BTC 1d | 2024-03-31, though 23 of its 24 hours are in the 1h file | yes |

- **Against `gaps_bars.csv`:** the 125 bars there are the same as mine to the last digit (open, high, low, close, number; volume to rounding).
- **Around the holes, ours are right:** the 48 XRP and 71 BTC hours we have give the same open, high, low and close. The number of trades is one or two higher in our BTC file in many hours (volume at most 2.3 % off in one, mostly under 0.1 %); XRP's hour 22:00 of 10 May lacks 3 trades and 5 % of its volume.
- **More than days are missing: three bars we HAVE are wrong,** closed without their last hour:
| bar | our close | true close |
|---|---|---|
| XRP 1d 2022-05-10 | 0.5070 | 0.51278 (+1.1 %) |
| XRP 4h 2022-05-10 20:00 | 0.5070 | 0.51278 |
| BTC 4h 2024-03-31 20:00 | 70,962.2 | 71,306.8 (+0.5 %; its high too: 71,107.8 for 71,323.9) |

  A repair must replace these three, not only add what is missing (`gaps_bars.csv` has XRP's day right; the 4-hour bars are not in it).
- **The 25 coins, 1h and 1d files, to 2026-08-31 (`gaps_check_scan.csv`): no other missing day where Kraken traded.** The other missing days are real:
  - 2018-01-12 (ETH, LTC, XRP, XMR, ZEC): Kraken closed from 11 January to 13 January about 11:00; bitcoin's row of that day is 9 trades at one price.
  - Before 2017: LTC 186 days (2013-10 to 2016-09), BTC 12 (2013-14), ETH 5 (2015): nobody traded.
- **Runs of 6 missing hours or more since 2018:** none where Kraken traded but XRP's. Two are halts of the whole exchange inside the windows: 2024-04-14 03:00 to 09:52 (18 of the coins lose 6 whole hours; bitcoin stops too) and 2025-11-01 14:59 to 21:46 (6 coins). The rest are quiet coins (DOGE to mid-2020, INJ in 2022, and the like).
- Not checked: runs under 6 hours; the 4h files bar by bar, but for the two above; the joined files.
