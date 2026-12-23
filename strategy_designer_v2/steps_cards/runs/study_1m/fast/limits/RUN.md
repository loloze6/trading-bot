# Direction 5, `limits`: strategies made of limit orders

Question: does a strategy whose entry is an order waiting for the price pay, counted on the orders really filled? Rules and bar: `../BRIEFS.md`. Days to 2021-12-31 only; **nothing from 2022 read except fills** (no gain computed).

## State (2026-12-24, 00:15 Paris)
| Step | Result |
|---|---|
| Fill simulator and its tests | done: 11 tests pass |
| Random entries | lose about the cost near the price; far from it they earn, because the price really comes back |
| Binance's minutes in place of Kraken's | **failed my own check**: a stricter fill is asked beside |
| A. Last hour's reversal at a limit | fails on the stricter fill |
| B. A fast fall bought, a fast rise sold, at a price set beforehand | **1 of 12 passes, by little** |

**Variants counted: 24** (6 distances of the random entries, 6 of A, 12 of B). Bar: t 2.9.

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

## Doubts
- The sample is a few large falls: 10 days hold more than half of the gain. The worst day is -10 % (2020-03-12).
- The coins are survivors: those that fell and died are missing, which flatters buying falls. Next test.
- "Purchases only" came to mind after seeing that sales lose: it is counted as new variants, not taken for free.

## Next
1. The same rule, unchanged, on every other coin Binance ever listed, dead ones included.
2. Purchases only, the ladder, the exit at a limit target.

## Not looked at
Quoting both sides of thin coins; our own reversal strategies apart from the trend ones; which hours or states make the falls that come back; forced closures (rule 6).
