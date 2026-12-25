# Which coin-windows are refused only because the price file misses a few days? (2026-12-25)

**One: XRP, window 20 (May to August 2022), on all three bar sizes. Our file is short; the exchange traded. A repaired file gives it back. The repair is enough: no rule "refuse only above x missing" is needed.**
25 common-record coins, by name; windows 1 to 32, to 2026-08-31; daily, 4-hour and hourly files (`gaps.py`, read only; nothing under `trading-bot/` changed).

## The gaps
| Coin, days missing | Window | Share of it | Refused today? | Did Kraken trade? (its own numbered list) | Whose |
|---|---|---|---|---|---|
| **XRP, 11 and 12 May 2022** | 20 | 2 of 123 days (49 hours, from 10 May 23:00) | **yes** | **yes: 20,584 and 13,936 trades** | **ours: file short** |
| BTC, 31 March 2024 (daily file; 1 hour in the hourly one, 23:00) | 25 | 1 of 121 days | no (one day is ignored) | yes: 17,719 trades | ours: file short |
| LTC, XRP, ETH, ZEC, XMR, 12 January 2018 | 7 | 1 of 120 days | no | none, up to 13 January about 11:25 | a real halt |
| LTC, 10 September 2016 | 3 | 1 of 122 days | no | none | a real absence |

- On the joined prices, no window is refused for a gap.
- Missing hours alone never refuse a window: the rule looks for whole days.
- `local_data/README.md` says that a hole inside a covered range is the exchange's own: not true for the first two.

## The repair works
Bars rebuilt from Kraken's public trades (`gaps_bars.csv`), no trade number skipped:

| | Trades | Hours our file has: open, high, low, close | Their volume | Hours it lacks |
|---|---|---|---|---|
| XRP, 10 to 13 May 2022 | 47,510 | 47 of 47 the same | up to 5 % apart in one hour | 49 |
| BTC, 31 March 2024 | 17,719 | 23 of 23 the same | up to 0.4 % apart | 1 |

- One more bar to mend: XRP's DAILY bar of 10 May has its close 1.14 % off, because its last hour is among the missing.
- To mend: XRP 1h (49 bars), 4h and 1d; BTC 1h (1 bar), 4h and 1d (1 day).

## What the two days were
XRP went from 0.5125 to 0.3840, with a low of 0.3314: the crash of May 2022. The file lost the worst two days of that year, and the rule then drops the four months around them.

## What the records did there
| Of the 291 old common records | |
|---|---|
| Left the window out for this hole | 210 |
| Left it out for the warm-up (a repair changes nothing) | 3 |
| Ran it (older rule) | 78: 61 daily, 9 on 4 hours, 8 hourly |
| Of these, held XRP at some time in it | 65: middle gain on XRP -3.6 %, from -18.0 to +45.7; 20 above 0 |
| Held it over the missing days | 5: the engine booked the three days as one, from -14.7 to +19.0 % |

- The two named this morning: wide-range-low-close-rebound (in v28) -17.4 % over 31 days held, 14.7 of it in that one jump; fading-dip-in-uptrend +3.7 % over 30 days.
- Of v28's 36 books, 5 held XRP there in their old record: -17.4, -2.6, -0.1, +0.2, +4.9 %. Of v8's 15, none did.
- So the window hides a loss more often than a gain (45 of 65), but the largest figures are gains, of books that were short. (One coin of 25; figures of that coin alone.)

## Conclusion
- **Given back by the repair: 1 coin-window**, for every record whose warm-up allows it (288 of 291 by the old records), of about 465 asked by each.
- **A rule with a threshold is not worth proposing:** it would act on this one window, and once the file is mended, on none. It would also let books be run across a crash that the file does not show.
- **What it would change (shared data, the operator's go):** every record remade today lacks this window and would need it run, one coin-window each; any XRP reading that looks back over May 2022 moves a little; BTC's 31 March 2024 enters every BTC record of window 25. Proof to ask then: a rerun compared file by file, only these dates different.
