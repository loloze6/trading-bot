# Venues: what the bot's own orders cost elsewhere (direction 23; 2026-12-24)
**State (14:00 Paris): measured on one morning.** Hyperliquid (2.6 bps a side less than Kraken) and Deribit (1.4 less) are cheaper than Kraken by the rule written before. **The one other place whose own pages open it by name to the EEA, OKX's X-Perps, is dearer (4.6 more).**
Neither cheaper place names France as excluded, which is not a permission, and I found no European licence for either. Access, who holds the money, past losses: `ACCESS.md`. A measure: 0 variant. No account, no order.

40 pictures of the public order books, one every 10 minutes from 07:10 to 13:40 Paris, 24 coins of the live bot, 9 books at 8 exchanges (`record.py`, `books.jsonl`: 35 requests failed of about 10,000, all Hyperliquid's "too many requests").
Rules in `cost.py`'s header, committed before the full table; numbers in `cost.json`, by coin in `by_coin.csv`.

## Cost a side, bps: published fee at market for the smallest customer + spread and depth
In brackets, Kraken on the same coins at the same minutes.
| Place | Fee (at market / waiting) | 25 USD | 250 USD | 2,500 USD | 25,000 USD | Difference at 250 (error, one morning) | Weight served at 250 / 25,000 |
|---|---|---|---|---|---|---|---|
| **Kraken Futures** | 5 / 2 | 8.1 | **8.2** | 9.2 | 16.5 | - | 100 / 100 |
| **OKX X-Perps** (EEA) | 5 / 2 | 11.4 (7.8) | **12.5** (7.8) | 17.6 (8.8) | 55.0 (11.3) | +4.6 (0.1) | 97 / 79 |
| **Hyperliquid** | 4.5 / 1.5 | 5.1 (7.8) | **5.2** (7.8) | 6.3 (8.8) | 8.6 (12.8) | **-2.6** (0.03) | 94 / 77 |
| **Deribit** | 3.5 / 1.5 | 6.2 (7.8) | **6.5** (7.8) | 7.1 (8.8) | 8.6 (14.0) | **-1.4** (0.02) | 97 / 97 |
| dYdX | 5 / 1 | 74 (7.0) | **75** (7.0) | 85 (7.7) | 146 (10.7) | +68 (0.8) | 64 / 64 |
| *Not open to France, or not what OKX offers in the EEA:* | | | | | | | |
| OKX, world contract | 5 / 2 | 6.4 (8.1) | 6.7 (8.2) | 8.1 (9.2) | 32.4 (16.5) | -1.5 (0.04) | 100 / 100 |
| Bitget | 6 / 2 | 8.1 (8.1) | 8.3 (8.2) | 9.9 (9.2) | 15.1 (16.5) | +0.2 (0.1) | 100 / 100 |
| Gate | 7.5 / -1 | 10.3 (8.1) | 11.1 (8.2) | 14.5 (9.2) | 44.9 (16.6) | +3.0 (0.1) | 100 / 96 |
| KuCoin | 6 / 2 | 11.3 (8.1) | 13.4 (8.2) | 18.9 (9.2) | 39.2 (14.0) | +5.3 (0.1) | 100 / 97 |

- Hyperliquid is under Kraken on each of the 23 live coins it has (0.5 on BTC and ETH, 9.5 on ATOM). X-Perps costs about Kraken's price on BTC, ETH, SOL, XRP, LINK, NEAR, and 10 to 25 more on ATOM, CRV, DOT, FIL, LDO, SHIB.
- At the full hour, when the bot trades, the same: Kraken 8.4, Hyperliquid 5.3 (8.1), Deribit 6.8 (8.1), X-Perps 12.5 (8.1). Same weight for every coin: the same order.
- Missing coins: GRT on Hyperliquid, Deribit and X-Perps; dYdX lacks more than a third of the weight.

## Funding, 90 days (25 September to 23 December), and what it does to the bot
Paid by a long, % a year, the bot's weights, Kraken on the same coins in brackets (minus = the long is paid): X-Perps +5.5 (-2.8), dYdX +4.9 (-1.4), Hyperliquid +1.5 (-2.8), Deribit -3.3 (-2.8), OKX world -0.4 (-3.1).
The bot's longs and shorts nearly cancel (average net +0.028 of the account in 2024), so little of it is felt. Against Kraken, % of the account a year, at the replay's natural size (22.6 times the account traded a year):
| | Trading | Funding | Together |
|---|---|---|---|
| Hyperliquid | +0.60 | -0.12 | **+0.5** |
| Deribit | +0.31 | +0.02 | **+0.3** |
| OKX X-Perps | -1.05 | -0.23 | **-1.3** |
| dYdX | -15.2 | -0.2 | **-15.4** |

At the larger size of finding 12 (55 % a year at Kraken's 9.5 bps): Hyperliquid about 65 %, less about 2 points of funding; Deribit about 61; X-Perps about 30. An order of size from its table, not a promise: it assumes the difference of this one morning all year.
Funding uses one average net position; coin by coin, or on days when the bot leans one way, it can differ.

## What this does not say
- **One morning, 24 December, a thin day.** The errors say how steady the morning was, not how another week or a violent hour would be. No order was sent: a quote seen is not a fill.
- At 25,000 USD some books served were too short and are left out of both sides, so that column flatters X-Perps (5 coins never deep enough); Hyperliquid's interface serves few levels, so its gaps are the picture's, not proof of a thin book.
- Not counted: moving money in and out, chain costs, tax, changing dollars into the collateral, the smallest order each place takes, and the work of connecting the bot.
- Binance (451) and Bybit (403) refuse this machine: left there.
- **A correction:** `cost.py` first took the coins' weights, the turnover and the net position from the replay to August 2026, reserved dates included (sizes traded and held, no gain). Found and cut to 2024 alone before the full table; preliminary numbers from three pictures had been seen, and none changes side.

## What it would need
1. The French regulator's list of 22 December 2026, which did not answer this machine, read by the operator; and a clear answer on whether an individual in France may use Hyperliquid or Deribit: **not known** here.
2. The same recording over a normal week in January, with a violent day in it if there is one.
