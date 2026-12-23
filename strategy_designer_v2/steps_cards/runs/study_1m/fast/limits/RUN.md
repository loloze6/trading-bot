# Direction 5, `limits`: strategies made of limit orders

Question: does a strategy whose entry is an order waiting for the price pay, counted on the orders really filled? Rules and bar: `../BRIEFS.md`. Days to 2021-12-31 only; **nothing from 2022 read except fills** (no gain computed).

## State (2026-12-24, 00:30 Paris)
| Step | Result |
|---|---|
| Fill simulator and its tests | done: 13 tests pass |
| Random entries | lose about the cost near the price; far from it they earn, because the price really comes back |
| Binance's minutes in place of Kraken's | **failed my own check**: a stricter fill is asked beside |
| A. Last hour's reversal at a limit | fails on the stricter fill |
| B. A fast fall bought, a fast rise sold, at a price set beforehand | 1 of 12 passes, by little |
| **C. Only the falls bought** | **6 of 8 pass** the bar of 3.3 |
| D. The same falls bought at market after the crossing | 3 of 4 pass (`k3 H4`: 2019 at 0.01) |
| The rules unchanged on 236 other coins, dead ones included | all pass the bar written for this test |
| **Candidate: `C k4 half`** | **sent to the study session; 2022 on not read, not downloaded** |

**Variants counted: 36** (6 distances of the random entries, 6 of A, 12 of B, 8 of C, 4 of D). Bar: t 3.3 (2.9 when B was read, at 24).

## Findings
**1. The simulator** (`sim.py`, `test_sim.py`). Prices nobody can predict give 0 before costs at every distance (error 1 to 4 bps). On the real minutes with the hours in disorder, orders 2 and 3 usual moves away still earned 6 and 30 bps: my control was wrong, not the fills. A shuffled minute keeps its own fall and return; without them every distance loses 10 to 37 bps.

**2. Kraken fills fewer orders than Binance shows** (`fills_check.py`, 2022-03 to 2022-12, fills only). Asked before: Kraken fills 85 % of Binance's fills. Found: 59 to 70 % (BTC and ETH 90 %).
| Binance went beyond the limit by | 0 to 2 bps | 2 to 5 | 5 to 10 | 10 to 20 | 20 to 30 | more |
|---|---|---|---|---|---|---|
| Kraken fills | 29 % | 41 % | 64 % | 87 % | 96 % | 99 % |

(Counting a fill when Kraken's quotes, not only its trades, go beyond our price.) In 2022 nobody traded in 48 % (BTC) to 99 % (ZEC) of Kraken's minutes. **So every strategy must pass on two fills: a tick beyond, and 20 bps beyond**, where the share filled equals the one by Kraken's own trades (14.1 against 14.4 % at 1 usual move).

**3. A, the last hour's reversal: the ceiling of 2.9 is not reachable** (`a_reversal.py`).
| Waiting at | Filled | t, a tick beyond | t, 20 bps beyond |
|---|---|---|---|
| the best price, out at market / limit | 90 % | -2.9 / -1.0 | -11.0 / -15.6 |
| 0.5 usual move | 47 % | 2.1 / 2.9 | -3.4 / -6.8 |
| 1 usual move | 22 % | 4.0 / 4.3 | 0.0 / -2.6 |

The orders missed would have made 54 to 135 bps, the filled ones 4 to 26. What is left is in the orders barely crossed: those Kraken often did not fill.

**4. B, levels set beforehand** (`b_levels.py`): every hour a purchase waits k usual hourly moves under the price and a sale above, 60 minutes; out at market 4 hours after the decision.
| k | Filled | Fills a day | Gain a fill, after costs: purchases / sales | t, a tick | t, 20 bps |
|---|---|---|---|---|---|
| 2 | 5.8 % | 30 | +50 / -26 bps | 3.85 | -0.03 |
| 3 | 2.1 % | 11 | +87 / -31 | 3.85 | 2.03 |
| **4** | 1.0 % | 5 | +127 / -21 | **3.96** | **2.97** |

Held 24 hours, past lows and highs of 1 and 7 days, and the usual move of the last day only: all fail.

**5. Trying to break k = 4** (`b_check.py`; a tick / 20 bps beyond):
| | t |
|---|---|
| as it is | 3.96 / 2.97 |
| without its 10 best days (they hold 53 / 70 % of the gain) | 2.77 / 1.34 |
| BTC and ETH alone | 2.33 / 1.42 |
| orders live a minute later | 3.97 / 3.00 |
| market orders at 19 bps | 3.26 / 2.34 |
| one hour late | 3.46 / 1.78 |
| Binance's perpetuals, 2020 and 2021 | 4.54 / 3.46 |

19 coins of 20 earn. **Falls come back, rises do not:** the sales lose everywhere.

**6. C, only the falls** (`c_falls.py`; each hour a purchase waits k usual moves under the close; `half`: out at a limit once half the way back is won, else at market after 4 hours). "Purchases only" was thought of after seeing that sales lose.
| | Right, of 100 | After costs, bps a fill | t, a tick | t, 20 bps | the same, one hour late | the same, without the 10 best days | A year, a tick / 20 bps |
|---|---|---|---|---|---|---|---|
| k 3, 4 hours | 61 | +87 | 5.28 | 4.36 | 3.46 | 3.29 | +40 / +31 % |
| k 4, 4 hours | 64 | +127 | 4.51 | 3.95 | 3.50 | 2.88 | +28 / +24 |
| k 5, 4 hours | 65 | +182 | 4.37 | 3.88 | 3.49 | 3.07 | +21 / +18 |
| k 4, 1 hour | 67 | +66 | 4.28 | 3.02 (fails) | 1.47 | 1.40 | +51 / +35 |
| k 4, 8 hours | 62 | +169 | 3.86 | 3.52 | 3.17 | 2.84 | +17 / +15 |
| ladder 3, 4, 5, 6 | 63 | +122 | 4.98 | 4.29 | 3.77 | 3.45 | +26 / +21 |
| k 3, half | 75 | +48 | 5.61 | 2.37 (fails) | 2.67 | 0.91 | +24 / +10 |
| **k 4, half** | **76** | **+92** | **6.69** | **4.63** | **4.00** | **3.57** | +21 / +14 |

**7. The candidate, `k4 half`** (`b_check.py C`; a tick / 20 bps beyond): Sharpe 3.29 / 2.28; years 2018 to 2021: 2.0, 2.2, 2.6, 5.1 / 1.2, 0.3, 1.6, 4.1; 20 coins of 20 earn; BTC and ETH alone t 4.7 / 2.7; market orders at 19 bps t 6.4 / 4.4; without the market's own move 6.5 / 4.4; Binance's perpetuals 2020 and 2021 t 6.7 / 4.9; worst day -5.1 / -5.4 % (2020-03-12). 2.6 fills a day over 20 coins, on 597 separate days. The money at work is 0.4 % on average, 45 % at most. A quarter of the risk in it takes the bot from 2.65 to 3.15 (a tick).

**8. No order needs to wait** (`d_market.py`): a market purchase in the minute after the crossing, 9.5 bps paid: `k 4` t 4.01, `k4 half` t 5.75 / 4.75; five minutes after the crossing `k 4` still 3.76. So the gain does not hang on doubtful fills; the waiting order saves the fee.

**9. Not the survivors' luck** (`others.py`; 236 other coins Binance listed to 2021, dead ones included, only when 1 million USD a day was traded; the 4 final coins not downloaded). Same years, so the same market falls: it tests the coins, not the years.
| Unchanged | Coins that earn | t, a tick | t, 20 bps | without the 10 best days |
|---|---|---|---|---|
| B, purchases and sales | 201 of 232 | 5.42 | 3.83 | 2.80 |
| purchases only, k 4 | 202 of 231 | 4.03 | 3.24 | 2.35 |
| **k 4, half** | 215 of 231 | 6.40 | 4.36 | 3.18 |
| at market, k 4 | 194 of 231 | 3.33 | 3.33 | 2.48 |

## Doubts
- **The years.** 2018 to 2021 only; 2021 is by far the best. A return measured on falls that came back in a market that recovered: one long fall that does not come back is not in the sample.
- "Purchases only" and `half` were chosen on the same days as they are judged on. The other coins confirm them, on the same market falls.
- 2018 and 2019 are weak on the 20 bps fill (1.2 and 0.3).
- In a fall every coin's order fills together: 45 % of the money at once, with no protection. The bot may be long at that moment too.
- Kraken's own spreads during a fall are not known here; 19 bps a market order was tried, not more.

## The last reading, ready and not run
`final.py`: the rule, the pass mark and the code are fixed; rehearsed on the days to 2021, it gives the published figures (6 of 6). It refuses to run without the yes on file, and a second time.

## What the bot would need (words only, no build)
Every hour, for each flat coin, cancel the last waiting order and place one at the new level; learn at once when it fills; then place the exit at a limit, and a market order at the 4th hour; count the money these orders could need. The market version needs only a look at the prices every minute.

## Next
1. The study session's answer on the candidate. 2. The bot's own position when these orders fill (days to 2021). 3. Which falls come back (after how large a move in BTC, which hours), only if the candidate holds.

## Not looked at
Quoting both sides of thin coins; our own reversal strategies apart from the trend ones; forced closures (rule 6); a protection under the entry.
