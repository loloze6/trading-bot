# Dig 20 `carry`: what could make the pair look better than it is (checker B, 2026-12-25, before the pair is computed)

The pair: a coin held, its perpetual sold for the same amount, funding received; BTC and ETH, half each. Rates to 2026-08-31; Kraken's rules read on 25 December 2026 on its public pages.

## First: the rates alone already miss the mark
Mark: interest + 2 points in each of 2022, 2025, 2026. Funding received, % of the coin's value, NO cost, NO capital beside the coin:
| | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (8 months; x 12/8) |
|---|---|---|---|---|---|---|---|
| BTC | 17.2 | 30.6 | 4.2 | 7.9 | 12.0 | 5.2 | 1.2 |
| ETH | 27.5 | 37.5 | 0.8 | 8.3 | 13.0 | 5.0 | 1.9 |
| Half each | 22.4 | 34.1 | **2.5** | 8.1 | 12.5 | **5.1** | 1.5 (**2.3**) |
| US 2-year yield (NOT the right rate, the only one on disk) | 0.4 | 0.3 | 3.0 | 4.6 | 4.4 | 3.8 | 3.9 |
2026 is under interest itself and 2022 would need a short rate under 0.5 %. 2025 would need one under 3.1 %. The short rate by year must still be fetched: FRED refused me once.

## The traps, by size
| # | Trap | Measured | What to do |
|---|---|---|---|
| 1 | **Kraken charges for losses not covered by dollars.** A coin that rises while its perpetual is sold makes just that loss. 0.0025 % an hour up to 100,000 USD of loss (22 % a year), more above | Never set back, % a year of the pair: BTC 12.3, 13.8, 0, 16.3, 12.1, 2.2, 0.1 (2020 to 2026); ETH 30.4, 60.6, 0, 11.0, 7.2, 1.6, 0.1. More than the funding in 2023 (both), 2024 (BTC), 2020 and 2021 (ETH). Set back each month: 0.4 to 3.7 | Charge it by the hour, and charge the setting back (1 to 3.5 times the pair traded a year, both legs, + 0.2 % conversion). The rate is on the global page; the European one says "charged hourly", no figure |
| 2 | **Rates "of Kraken" are Binance's before December 2025**; Kraken's public service keeps 12 months | On the days both exist in 2026: BTC 1.20 against 1.74, ETH 1.85 against 1.04: up to 0.8 point either way | Say which years are a stand-in: all but the last. The file's day-by-day link of 1.00 with Binance proves nothing, it IS Binance |
| 3 | **A rate per hour in rows 8 hours apart** | Summed as they are, 2024 gives 1.5 instead of 12.0; multiplied twice, 96 | x hours to the next row, once; hold to the sums above |
| 4 | **Money used.** The yield is on the coin's value, not on the account | With the coin NOT taken as margin, the seller needs dollars beside it: at half the coin's value, every figure is divided by 1.5 | Divide by all the money tied up, the reserve for a rise included |
| 5 | **Margin when the price rises** | Largest rise from a low inside a year: BTC +179 % (2024), ETH +248 % (2025); in 24 h +17 %, +26 % | At the hour, with the bot's worst days on the same margin. Haircut 1 % on BTC and ETH, and it applies to unrealized gains not in dollars too. In Europe PF_ETHUSD is shown at 10 times at most, not 100 |
| 6 | **Interest: right year, right rate** | The 2-year yield is not what a dollar at rest earns: it ran ahead of the short rate in 2022 and under it in 2023-24 | Short rate by day. In EUR if the owner's idle money is in EUR. What Kraken pays on idle balances: not found on its derivatives pages |
| 7 | **The spot leg's fee** | Kraken spot, lowest step 0.40 % maker, 0.80 % taker (survey of 19 July 2026, to check again), not 9.5 bps. In and out as taker: 1.6 % of the coin, plus the perpetual's | Charge it in full; one entry and one exit over 6 years hides it, so show it also for one year held |
| 8 | **USD against USDT.** Binance's spot is in USDT, Kraken's mark in USD | Mixing them gives false gaps: -264 bps on 12 May 2022, where Kraken's own spot shows +41 | Both legs in dollars on Kraken |
| 9 | **The gap at the worst hours** | On Kraken, hour's close: BTC -91 to +85 bps, ETH -523 (5 August 2024) to +97. Worst day by the gap alone: BTC -0.21 point, ETH -0.38. So the -1 % a day mark is not where it dies | Two hours to look at by the minute: ETH 5 August 2024 03:00 and 10 July 2025 21:00 UTC (the second looks like a late mark: 2,868 against 2,975, equal an hour later) |
| 10 | **Which hour's rate** | Kraken sets an hour's rate from the hour before (page summary, to read again) and settles hourly | One form never changed does not need it. Any rule "in when funding is high" does: use only rates already settled |
| 11 | **An average hides the weeks the seller pays** | Of 100 weeks: BTC 36 in 2026, 10 in 2022; ETH 33 in 2022, 25 in 2026. Worst week -0.56 and -1.18 % | Show weeks and the longest stretch |
| 12 | **Funding is paid on the marked value**, not on the entry value | A coin that doubled pays twice the dollars | Rate x value at that hour, over the account of that hour |

## Not measured
Liquidation fee and one-leg fills; taxes; the exchange itself failing while it holds both legs (the reason the pair pays more than a bill); limits on collateral by size.

## Files
`traps.py` -> `traps.txt` (its gap lines mix USD and USDT: trap 8), `gap.py` -> `gap.txt` (dollars), `charge.py` -> `charge.txt`. Kraken pages: `support.kraken.com/articles/` `4844392809620-Fees-for-Multi-Collateral-Futures`, `fees-for-derivatives-trading-eea`, `collateral-currencies-eea`, `perpetual-contract-specifications-for-clients-in-the-eea`.

## Added the same evening: Kraken's own rates exist since 22 March 2022, and the short rate (20:15 Paris)
**Correction of trap 2.** Our own file has Binance's rates before December 2025, and Kraken's API keeps 12 months; but Kraken also publishes its whole history as a file (`support.kraken.com/articles/export-historical-funding-rates`, to 1 February 2026; the same as its API on the 1,096 hours both have). No stand-in is needed from 22 March 2022.
**The most the pair can give** (half BTC, half ETH; no price, no cost, no money beside the coin), points less the 3-month Treasury bill (treasury.gov, the day before's rate); `own_rates.py`:
| | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (243 days) |
|---|---|---|---|---|---|---|---|
| The bill, % | 0.4 | 0.05 | 2.1 | 5.3 | 5.2 | 4.2 | 2.5 |
| Binance's rates less the bill | +22.0 | +34.0 | **+0.4** | +2.8 | +7.3 | **+0.8** | **-1.1** |
| Kraken's own less the bill | | | **-7.8 or -5.5** (from 22 March; the bill of the whole year) | +3.9 | +10.8 | **+1.5** | **-1.0** |

**The mark (+2 in each of 2022, 2025 and 2026) is missed in all three, on both sources, before any cost.**
- **Settled later the same evening: per hour (`../live_funding/RUN.md`), so -5.8 % and -7.8.** As first written: to 29 September 2022 Kraken's rows are 4 hours apart. Per hour, 2022 sums to -5.8 %; per 4 hours, -3.4 %. For the same gap of price those rows are 2.3 to 3.4 times the later hourly ones (`unit.py`): nearer to a rate per 4 hours, not proven. Whoever uses these months must say which.
- **2022 was ETH's:** the seller paid, most of all in August and September (ETH's change of system, 15 September 2022). On Kraken the seller paid in 77 weeks of 100 that year, 31 in 2026, 4 to 9 between.
