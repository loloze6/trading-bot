# Insurance: being paid to insure others against swings (direction 20; 2026-12-24, 02:01 to 02:15 Paris)
**State: closed, no candidate. 4 variants. Nothing from 2025 on was asked for.** The index says people overpay; at the prices buyers really offered, nothing of it is left. Nothing could have passed in any case: real prices for 13 of the 36 months only.
Rules in each script's header, committed before its result; `sell.py`'s was changed once, before any option price was opened (why: below).

## 1. The plain measure (`index.py`, `index.json`, `index_months.csv`): yes, on paper
Deribit's index (the swing expected over 30 days) on the 1st of each month against the swing that came, 2021-04 to 2024-12, 45 months:
| | Expected | Came | Seller paid, months of 100 | Points | In money (squares), points | t | Worst months |
|---|---|---|---|---|---|---|---|
| BTC | 65 % | 57 % | 69 | 8.6 | 5.8 | 2.2 | 2021-05: -52, 2022-11: -27, 2024-08: -24 |
| ETH | 77 % | 71 % | 67 | 5.9 | 2.1 | 0.5 | 2021-05: -158, 2024-08: -43, 2022-05: -42 |

By year, in money: BTC 11.5, 6.3, 3.7, 3.2; ETH 1.5, 2.8, 3.9, 0.0. When the coin falls over 10 % in the month the seller loses: BTC -3.9, ETH -16.4. **In the 11 months the bot lost, the seller was paid 10 times**
(BTC +15.6, ETH +17.6): the bot loses in quiet markets. The link with the bot's months is -0.28 and -0.41. That made it worth going on.

## 2. The sale at real prices (`sell.py`): nothing
Tardis gives every quote of the first day of each month free. Sold on the 1st at 12:00 UTC at the best price OFFERED, kept to the expiry, hedged once a day, Deribit's fees, the whole coin's worth held as guarantee.
**Its free limit closed us out after 27 of 69 days** (data limit, for 23 days; not got round). None of the 27 is one of the four storms: they flatter the seller.
So the 45 months were also estimated: index x the ratio of price got to index seen on the real months. The estimate agrees with the real sales (written before: gap under 0.7, correlation 0.9): gaps 0.01, 0.06, -0.44, -0.15; correlations 0.98, 0.96, 0.90, 0.94.
| Gain a month, % of the money held (t) | Real, 2019-06 to 2021 (13 months at most) | Real, 2022 to 2024 (13) | Estimate, 2021-04 to 2024 (45) | Won, of 100 | Worst month | Worst fall |
|---|---|---|---|---|---|---|
| A: 30 days, at the money | 0.69 (0.6) | -0.14 (-0.2) | -0.02 (0.0) | 49 | -10.9 (2021-05) | 21 % |
| B: 7 days, at the money | 0.17 (0.2) | -0.72 (-1.6) | -0.11 (-0.3) | 53 | -7.4 (2021-09) | 22 % |
| C: 30 days, tail bought back | -0.32 (-0.5) | -0.27 (-0.5) | -0.65 (-2.0) | 42 | -6.9 (2022-02) | 32 % |
| D: 7 days, tail bought back | -0.28 (-0.7) | -0.57 (-1.5) | -0.67 (-2.8) | 40 | -4.9 (2021-12) | 33 % |

- An hour later, or with half the bid-ask difference saved, no variant becomes positive in 2022 to 2024.
- A by year (estimate): 2.4, 12.9, -6.8, -9.5 % of the money.
- **Beside the bot it takes away:** 2021-04 to 2024, Sharpe 2.36 alone; with a quarter of the risk in A 2.27, B 2.18, C 1.86, D 1.77. A day at a 20 % fall: 0.167 %, with A 0.140 %. A still earns 2.8 % a month in the 11 months
  the bot lost, and gives it back in the others.
- 2020-03, estimated from past swings: A -6.6 % (BTC) and -5.6 % (ETH) at the expiry. The way there was worse and is not known: no index existed to value it. B's options had expired on the 6th, before the fall: luck of the calendar.

## 3. Why the index misled (`where.py`, variant A, % a month after costs)
| Sold at | BTC | ETH |
|---|---|---|
| the index itself | 1.52 | 1.00 |
| the real middle price | 0.50 | -0.25 |
| the price buyers offered | 0.37 | -0.41 |

An option at the money is 8 % cheaper than the index (0.92 of it). The index also counts the options far from the price, which are dear: the overpaid part is the protection against ruin. Whoever sells only the ordinary part gets nothing;
whoever buys that protection back (C, D) pays for it. Fees and hedging cost 0.3 % a month, the bid-ask difference 0.15.

## Not looked at
Selling the far options alone (where the overpaid part is, and the ruin too); other days than the 1st; hedging more often; the 42 days missing (free again about 2027-01-15, or paid); coins other than BTC and ETH.

## In plain words, for the operator
- **What it is:** like an insurer, you are paid a premium each month and pay out when bitcoin moves much, up or down.
- **What it would add beside the bot:** nothing by these figures, and it would lower the bot's gain at the same worst fall.
- **What it would need:** another exchange (Deribit); the bot cannot trade options. Smallest order there today: 0.01 BTC or 0.1 ETH (options paid in dollars), 0.1 BTC or 1 ETH (paid in coins). Whether you may open an account there was not checked.
- **What could go wrong:** months of small gains, then one such as May 2021 that takes about 11 % of the money held. With borrowed money it is worse: the exchange can close the position at the worst moment.
- **Advice:** drop it.
