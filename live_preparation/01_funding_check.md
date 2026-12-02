# Stage 1: what perpetual futures' funding would cost portfolio v8

Status: in progress (2026-12-02). A picture, no backtest rerun. The scripts: `funding/`; the fetched data:
`funding/data/`; the run's outputs: `funding/out/`.

## Question, one line
**If v8 traded perpetual futures instead of spot, how much would funding take from its return, year by year?**

The operator: "funding normally are very small and not changing critically the result; do a quick assessment check to
double confirm".

## Definition (plain words first)
- **A perpetual future** is a futures contract with no end date. To keep its price close to the coin's spot price,
  the holders of the two sides pay each other at regular times: this payment is **funding**.
- **The funding rate** is the size of one payment, as a share of the position's value. When it is positive, the longs
  (betting on a rise) pay the shorts; when it is negative, the shorts pay the longs. Binance pays every 8 hours; Kraken
  Futures (the venue the bot targets) pays every hour, at a rate quoted per hour.
- **What v8 pays on a coin and a day** = v8's net position on that coin that day × the sum of that day's funding rates
  on that coin. A long pays a positive rate; a short receives it.
- **v8's net position on a coin and a day** is built as the portfolio builds its return (`combine.py`, rule 6): each
  strategy's position on that coin (+1 full long, −1 full short, 0 out) times its weight in v8, summed over the 15
  strategies; then, as the portfolio's daily return is the mean over the coins it trades that day, its daily funding
  is the mean over the same coins of their funding. The position paying a day's funding is the one held after the
  previous day's close (the one that earns that day's return).
- **v8's yearly funding cost**, in points, is the sum of its daily funding over a year (a cost of 1 point takes v8 from
  +21.6 % to about +20.6 % a year).

## Expected outcomes, written before computing
| Outcome | What it would look like | What it would mean |
|---|---|---|
| A. Negligible | under 1 point a year, every year | spot is a fair stand-in; stage 1 closed |
| B. Small but visible | 1 to 3 points a year, mostly in the bull years (2021, 2024) when funding is high | v8 holds; noted for the bot's parameters (stage 3) |
| C. Material | several points a year, mostly from long exposure in rising years | v8's long side to be judged again after funding before going live |
| D. A gain | a net receipt (v8's shorts receiving more than its longs pay) | spot understates v8 slightly |

The designer's guess: A. v8 is out of the market most days and long on many of the days it is in, so it pays; but its
net position, averaged over its coins, is small (its weights are 0.1 to 0.33 and most strategies hold a few days at a
time), so a typical rate of 0.01 % per 8 hours (about 11 % a year on a full position held all year) should shrink to a
fraction of a point.
