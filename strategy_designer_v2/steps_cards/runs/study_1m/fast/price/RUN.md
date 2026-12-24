# Dig 9: what would exist if a trade cost less?
**State (24 December, 16:20 Paris): part 1 done** (learning in agitated markets, the whole bot, Kraken's fee steps). Fixed positions, only the price of a trade changes. Rules and expected outcomes committed before the figures (`tonight.py`, 462cf4e27da); numbers in `tables/tonight.json`.
These are not past results: today's prices are laid on 2022-26. No order, no account opened; who may trade at the cheaper places is not known (`venues/ACCESS.md`).

## Part 1: % of the account a day, by cost of a trade (error)
| Bps a side | Learning, in the state | Learning, all | Whole bot |
|---|---|---|---|
| **Kraken's own, coin and year** | +0.11 (0.07) | -0.30 (0.09) | **+0.115 (0.03)** |
| 9.5 | +0.15 (0.07) | -0.09 (0.09) | +0.124 |
| 8 | +0.19 (0.07) | +0.01 (0.09) | +0.132 |
| 6.5 | +0.23 (0.07) | +0.10 (0.09) | +0.141 |
| **5** | **+0.27 (0.07)** | +0.19 (0.09) | +0.150 |
| 3.5 | +0.31 (0.07) | +0.29 (0.09) | +0.159 |
| 2 | +0.35 (0.07) | +0.38 (0.09) | +0.167 |
| Before costs, bps a dollar | 15.3 (2.6) | 8.1 (1.4) | 30.8 (5.6) |
| Accounts traded a day | 2.6 | 6.3 | 0.58 |
| Worst fall at Kraken's own, 8, 5 | 54, 45, 41 % | 100, 82, 65 % | 20, 19, 19 % |
| **Brought to a 20 % worst fall**, at own, 8, 5 (size known afterwards) | 0.03, 0.07, **0.12** | -0.01, 0.00, 0.05 | 0.12, 0.14, **0.16** |
| Word | **KILLED BY COST** | **KILLED BY COST** | alive |

"In the state": the checker's C12 count, given back exactly (+4.1 bps x 2.60). Funding always paid.

Learning in the state, by year, % a day (error):
| | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| at 8 | -0.01 (0.12) | +0.18 (0.08) | +0.53 (0.18) | +0.16 (0.20) | +0.04 (0.14) |
| at 5 | +0.05 (0.12) | +0.22 (0.08) | +0.69 (0.18) | +0.24 (0.20) | +0.10 (0.14) |
| before costs, bps a dollar | 7.6 | 23.4 | 18.0 | 13.7 | 10.4 |

**What it says**
- **Something is there before costs, in the state: 15.3 bps a dollar, 5.8 errors, above 0 each year.** Its trades pay 11.2 bps a side at Kraken on average, so three quarters of it goes to the cost. That is cost, not emptiness.
- **At 5 bps a side it would leave 2.5 times what it leaves today; but at the bot's own risk (20 % worst fall) it is still below the bot,** 0.12 against 0.16 % a day.
- **The recent years do not show it, even cheap:** 2025-26 together at 5 bps, +0.18 (0.13). One hour late, all years: +0.20 (0.07) at 5, +0.03 (0.07) at Kraken's own. Without its 10 best days: 0.16 at 5, 0.08 at 8.
- The bot hardly cares: it trades little. From its own cost to 5 bps: +0.035 % a day; 2025-26: 0.045 to 0.070 (0.05).
- The state was drawn with Kraken's cost and kept; its line of 13 was drawn on these years. With a line known beforehand: the same (+0.29 at 5, +0.11 at own).
- **Against what I expected:** learning in all states is not empty (8.1 bps, 5.9 errors); I had written 2 to 4. It is worth 0 at 8 bps a side.

## Kraken's own fee steps
Its public list (`futures.kraken.com/derivatives/api/v3/feeschedules`, read 24 December 2026, 15:08 UTC, "Linear Multi-Collateral Rebate Fees"; the "MTF" list, Europe's kind of venue, has the same steps at market). Volume of 30 days, futures only: spot does not count (support page, updated 16 November 2026).
| 30-day volume, USD | Fee at market, bps | Bot reaches it with an account of | Worth to the bot, a year |
|---|---|---|---|
| under 5 million | 5.0 | | |
| 5 million | 4.5 | **about 290,000** | +1.1 points |
| 10 million | 4.0 | 575,000 | +2.1 |
| 15 million | 3.5 | 860,000 | +3.2 |
| 25 million | 3.0 | 1.4 million | +4.2 |
| 50 million | 2.5 | 2.9 million | +5.3 |
| 100 million | 2.0 | 5.7 million | +6.4 |

- **Out of reach, and mostly undone if reached:** at such an account the orders are larger, and an order of 2,500 USD already costs 1 bp more than one of 250, one of 25,000 costs 8 more (`venues/`).
- Learning in the state would reach the first step at 64,000 USD, above the 11,000 to 17,000 its orders have room for (C12).
- The same address also gives two "Consumer" lists at 25 bps. The bot paid 5 bps on its real order of 9 December (`live_preparation/06_live.md`), so it is not on them.

## The bot AND learning in agitation, held together (`mixed.py`, `tables/mixed.json`)
Asked by the study session. The combination rule is the one settled before (`size/mix.py`, 0a49a39778d), unchanged. Mark written first: Sharpe +0.2 over the bot alone at the same cost, and at least as much a day; what counts is learning filled a minute late at Kraken's mark. 12 readings, all below.

| Bps a side | Bot alone: Sharpe; % a day at a 20 % fall | **With learning, a minute late at the mark** | At once | One hour late |
|---|---|---|---|---|
| Kraken's own | 1.65; 0.106 | **-0.29**; 0.078 | -0.11; 0.099 | -0.29; 0.066 |
| 8 | 1.90; 0.130 | **-0.07**; 0.126 | +0.11; 0.143 | -0.07; 0.109 |
| 6.5 | 2.02; 0.139 | **+0.02**; 0.143 | +0.20; 0.160 | +0.03; 0.136 |
| 5 | 2.14; 0.149 | **+0.12**; 0.160 | +0.30; 0.177 | +0.13; 0.166 |

(Sharpe: gained over the bot alone.) **NOT KEPT: a minute late, no cost passes, 5 bps included.** It passes only filled at the very price of the signal (6.5 at the limit, 5), a price one cannot have (D3).
- By year at 5 bps, a minute late, Sharpe gained: 2022 **-0.57**, 2023 +0.56, 2024 +0.52, 2025 +0.06, 2026 +0.10. 2025-26 together: +0.08. All the help is in 2023 and 2024, as in the earlier final mix of `size/`.
- **They are not independent:** link by day 0.24, and 0.28 in 2025-26. Had they been, the same gain would have given +0.40 (0.27 to 0.56) at 5 bps in place of +0.12, and +0.17 at 8 in place of -0.07.
- The minute itself: learning alone goes from a Sharpe of 0.74 to 0.33 at Kraken's own cost, 1.84 to 1.44 at 5.
- "A minute late at the mark" = Kraken's hourly mark, each trade paying its coin's move from hh:00 to hh:01 on Binance's perpetual (the mark by the minute is not on disk for these years).

## Learning in agitation, filled a minute late at the mark (`late.py`, `tables/late.json`)
Same days as the section above, in the two factors; it trades 2.6 accounts a day. **Read this, not part 1's column, which is at the signal's price.**
| Net bps a dollar; % a day (error) | All | 2022 | 2023 | 2024 | 2025 | 2026 | 2025-26 |
|---|---|---|---|---|---|---|---|
| Kraken's own cost | **1.8; +0.05 (0.07)** | -11.3; -0.20 (0.12) | 6.2; +0.07 (0.07) | 5.6; +0.29 (0.18) | 2.2; +0.06 (0.19) | -0.6; -0.01 (0.14) | 1.3; +0.03 (0.13) |
| 5 bps | **8.0; +0.21 (0.07)** | -0.9; -0.02 (0.12) | 15.5; +0.18 (0.07) | 10.8; +0.57 (0.18) | 7.0; +0.19 (0.19) | 3.8; +0.07 (0.14) | 6.0; +0.14 (0.13) |

The minute takes 2.7 bps of the 15.7 before costs. At Kraken's cost nothing is shown; without its 10 best days -0.06 % a day (at 5 bps: +0.10).
