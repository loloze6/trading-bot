# Direction 30, crash: what the worst hours would really have cost the bot

**2026-12-24, 10:15 Paris. Answer: a check before sending is NOT worth building, by the rule written before. On the bot's own orders of the 18 most violent hours since 2022-03 it would have saved 0.00 % of the account. The one case where it would help, such an hour falling at midnight, was never seen.**

## What was done
The 12 hours with the largest fall and the 6 with the largest rise of our average coin (mark price, 2022-03-22 to 2026-08-31; `hours.py`, committed first): their start and their end, 34 moments. The bot's own orders there (`orders.py`), at the size of a 20 % worst fall (9.96), 20 seconds after, on books rebuilt from Kraken Futures' past order events, under the order type's real limits (1 % beyond the best price; refused over 20 % from the mark). Rules, checks and the reading: `fills.py`, before any book.
The 9 coins missing from the hourly records were rerun (`hourly.py`): equal to the committed file on 48,060 coin-days.

## The bot's own orders: 104, at 19 of the 34 moments
| % of the account lost against the mark, all moments together | 540 and 10,000 USD | 100,000 USD |
|---|---|---|
| Charged by the replay (9.5 bps) | 0.063 | 0.063 |
| **Today, no check** | **0.116** | **0.136** |
| Check at 1 % / 2 % / 5 % | 0.128 / 0.116 / 0.116 | 0.146 / 0.136 / 0.136 |
| of today's: exits, entries | 0.065, 0.051 | 0.077, 0.059 |

- Everything was filled at the first sending. The farthest best price it met: 1.9 % from the mark (ADA, 2025-03-02). Dearest order: 0.016 % of the account.
- In 10,000 USD: 11.6 USD in four and a half years of worst hours, against 6.3 charged. The 1 % check would have cost 1.2 USD more: waiting met worse prices.
- 2 orders of 104 have no book and are left out.
- Why so little: the daily strategies trade at midnight, and none of the 18 hours is midnight. In the crash of 2025-10-10 the bot had ONE order (FIL, 0.4 % of the account, 21:00).

## What ANY order would have met (250 USD, each coin, both sides, 1,398 orders)
| | All 34 moments | Without 2025-10-10 |
|---|---|---|
| Best price over 1 % from the mark, of 100 | 7.2 | 3.8 |
| over 5 % | 1.6 | 0.1 |
| Not filled at all, of 100 | 0.7 | 0.0 |
| Average cost today / check 1 / 2 / 5 %, bps | 31 / 20 / 22 / 25 | 23 / 19 / 20 / 23 |
| 99 of 100 under; the dearest, bps | 673; 1,897 | 200; 523 |

So the danger is one hour, 2025-10-10 22:00, not violent hours in general: 64 of 100 orders would have met a best price over 1 % away there.

## The rule's answer
Saved on its own orders by the best version: 0.00 % (0.5 asked). The bot's largest order (4.1 % of the account) on the unluckiest coin and side (DOT sold, 2025-10-10 22:00): 0.77 % lost today, 0.77 to 0.82 with a check. **Neither condition is met.**

## Read AFTER the result (`after.py`, decides nothing)
- **The far best prices are only partly confirmed.** 43 coin-sides over 2 % from the mark; 28 had a market trade on that side within a minute; 10 of the 28 near that best price or worse, the middle one 3.8 % better for us. Either the price came back within the minute, or the rebuilt book lacks orders nobody touched. The costs above are therefore more likely too high than too low.
- **If such an hour fell at midnight**, on the average cost of any order at 2025-10-10 22:00:
  | Midnight | Ordered | Today | With a check |
  |---|---|---|---|
  | a middle one | 20 % of the account | -0.5 % | about -0.2 % |
  | a heavy one (1 in 20) | 63 % | -1.5 % | about -0.5 % |

  One hour like it in 4.4 years, and one chance in 24 that it falls at midnight.
- On ONE order of 4.1 % at that hour, the 1 % check could save up to 0.9 % of the account (LDO bought) or cost 0.7 % (ONDO bought): it is a bet on the price coming back, not a protection.

## For the operator
| Account | What the worst hours cost its own orders, 4.4 years, beyond what the replay charges | The heavy midnight in such a crash: today / with a check |
|---|---|---|
| 540 USD | 0.3 USD | 8 / 3 USD |
| 10,000 | 5 USD | 150 / 50 USD |
| 100,000 | 73 USD | about 1,500 / 500 USD |

**Not worth building now.** If it is ever built for another reason, 2 or 5 % rather than 1: the 1 % check delays orders that were fine. What matters more in such an hour is the position already held: not measured here.

## Limits
18 hours, one true crash. The mark itself is doubtful in such minutes. How late or whether Kraken serves an order when overloaded, liquidation, and the live cap of 3 x the account are not in. Spot records for 16 coins' hourly orders, the traded prices for the 9 others.
