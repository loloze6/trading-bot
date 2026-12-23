# The checker's answers (study 1M, second wave)
| # | What | Answer | Files |
|---|---|---|---|
| 1 | The shared judge `fast.py` | HOLDS for the bar (daily returns, Sharpe, t, late, final); five things to know, below | `my_judge.py`, `check_judge.py`, `check_modes.py`, `judge_*.json`, `modes.json` |

## 1. `fast.py`
Own judge written from the header's words, bar by bar; 9 made-up signals x 1h, 4h, 1d x as decided and one bar late, days to 2021. Largest gap on a day's return: under 1e-16; every Sharpe the same. The late and final modes were run on made-up prices only (no real price after 2021 read): right first and last day, second final read refused.

| Fault or limit | Measured | What to do |
|---|---|---|
| "gain a trade after costs" and "longs, shorts: after costs" leave out the cost of getting out when a trade ends flat | rare trades of 3 bars: 1h -2.4 shown, -11.9 true; 4h +8.5 shown, -1.0 true; 1d +52.7 shown, +43.2 true | Read bar (b) on the late Sharpe, never on this line |
| `panel("15min")` is not 15 minutes: one bar in four has a price, and the bar 00:00-00:15 holds the close of 01:00 | BTC 2021-06: 720 prices in 2,880 bars. "One bar late" gives the same figure as on time (Sharpe -3.97 and -3.97), so that test tests nothing | Do not use it; `panel_from` with true 15-minute closes |
| The money traded only to keep positions equal is not charged (the engine charges it) | always long: 4.8 % of the account a year at 1h, 2.1 at 4h, 0.9 at 1d; always short: 11.5, 5.7, 2.4 | Matters for a bet always in position decided at 1h |
| Before a coin has a funding rate (all days before 2020) it supposes +8.7 % a year, which a SHORT receives | always short, 1d: Sharpe -1.53 with it, -1.59 without | Show a short bet without it |
| "One bar late" fills at the last price seen when the next bar has none | 1h: 3.1 % of the bars; last hour reverses, late: Sharpe -7.40, -8.40 when filled at a price that exists | Only for bets on thin coins |
