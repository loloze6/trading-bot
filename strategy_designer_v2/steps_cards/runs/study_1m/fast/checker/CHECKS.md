# The checker's answers (study 1M, second wave)
| # | What | Answer | Files |
|---|---|---|---|
| 1 | The shared judge `fast.py` | HOLDS for the bar (daily returns, Sharpe, t, late, final); five things to know, below | `my_judge.py`, `check_judge.py`, `check_modes.py`, `judge_*.json`, `modes.json` |
| 2 | The bot's own figure, finding 11 (+55 and +42 % a year) | HOLDS as arithmetic, on what was rebuilt; what it hangs on, below | `rebuild_bot.py`, `rebuild_traded.py`, `check_orders.py` and their `.json` |

## 1. `fast.py`
Own judge written from the header's words, bar by bar; 9 made-up signals x 1h, 4h, 1d x as decided and one bar late, days to 2021. Largest gap on a day's return: under 1e-16; every Sharpe the same. The late and final modes were run on made-up prices only (no real price after 2021 read): right first and last day, second final read refused.

| Fault or limit | Measured | What to do |
|---|---|---|
| "gain a trade after costs" and "longs, shorts: after costs" leave out the cost of getting out when a trade ends flat | rare trades of 3 bars: 1h -2.4 shown, -11.9 true; 4h +8.5 shown, -1.0 true; 1d +52.7 shown, +43.2 true | Read bar (b) on the late Sharpe, never on this line |
| `panel("15min")` is not 15 minutes: one bar in four has a price, and the bar 00:00-00:15 holds the close of 01:00 | BTC 2021-06: 720 prices in 2,880 bars. "One bar late" gives the same figure as on time (Sharpe -3.97 and -3.97), so that test tests nothing | Do not use it; `panel_from` with true 15-minute closes |
| The money traded only to keep positions equal is not charged (the engine charges it) | always long: 4.8 % of the account a year at 1h, 2.1 at 4h, 0.9 at 1d; always short: 11.5, 5.7, 2.4 | Matters for a bet always in position decided at 1h |
| Before a coin has a funding rate (all days before 2020) it supposes +8.7 % a year, which a SHORT receives | always short, 1d: Sharpe -1.53 with it, -1.59 without | Show a short bet without it |
| "One bar late" fills at the last price seen when the next bar has none | 1h: 3.1 % of the bars; last hour reverses, late: Sharpe -7.40, -8.40 when filled at a price that exists | Only for bets on thin coins |

## 2. Finding 11
**Five daily strategies, the most held (13 or 14 of the 14 windows), from raw prices with own signals and own account.** 175,061 coin-days, 12,324 of them held: none differs. Largest gap: position 0.000005, return 0.00001. Every signal is a rolling window ending at the bar and the position earns from the next close: no position uses a later price. The share traded differs on PEPE only (up to 0.47 on a day, under 0.2 % of a strategy's trades in all; probably its price rounded in the engine's files, not traced).

**Weights.** Made again with own solver:
| Weights made from | Largest gap with the study's daily series |
|---|---|
| the windows before only | 0.000002 |
| with the window itself | 0.0023 |
| all windows | 0.0031 |

So a window's weights use only the windows before it.

**The table**, own weights, costs and funding: +55.2 % a year (Sharpe 1.77) with the trades sent, +42.3 % (1.60) with every trade; each year the same as the study's.

**The 82 % of trades sent** (measured by the study on v28, not on this replay): for the 60 daily strategies here one order a coin a day is 76 % of the strategies' own trades. 82 % is on the careful side. Not measured for the 4h and 1h ones.

**What it hangs on**
| | A year | Sharpe | A year from 2025 |
|---|---|---|---|
| As published | +55.2 % | 1.77 | +14.2 % |
| Without its 10 best days of 1,690 (its worst kept) | +25.2 % | 1.24 | -4.1 % |
| Without its 2 best coins (ZEC, ETH) | +36.2 % | 1.65 | +3.5 % |

Each at its own size for a 20 % worst fall. No coin carries it (all 25 earned; the best, ZEC, 18 of 220 points). November 2024 alone gave 40 of the 220 points. 37 months of 56 up. It holds 0.33 times the account on the middle day, at most 1.97.

**Filled one hour after the close it decided on:** the 5 strategies together, Sharpe 0.79 becomes 0.70 (t of the difference -0.8): no sign that they live on a price they cannot have. One of them does lose most of it (volatile down day: 0.54 to 0.15).

**Not checked:** the 71 other strategies' signals (the sixteen 4h and 1h ones included); who is held in a window. That list is not free of hindsight: step 5's verdict is read on all years (`judge_rule.py` says so), and the ideas were written in 2026.
