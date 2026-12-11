# Sizing: the multipliers between a strategy's forecast and a coin's order

(Shared definition. Written 2026-12-07 from the operator's sizing discussion, topic 66
(`../topics/66_sizing-a-coin-s-money.md`, its measures in `../runs/f5_sizing/`). Read by: the portfolio's version
(`orchestration/combine/`), the live bot's portfolio file (`live_preparation/03_size.md`, `03_coin_scaling.md`).)

## Business objective, one question
**How is a strategy's forecast turned into a coin's position, so that the portfolio takes the risk the operator chose,
and each multiplier has one job, one name and one rule for when it is computed again?**

## The chain, for one coin
```
forecast (each strategy)                    average absolute 10 on the days it speaks (forecast.md)
  x position volatility factor               per strategy and coin, every bar
  x weight                                   per strategy (portfolio rule 5)
  = the strategy's allocation of the coin's money
summed over the coin's strategies (opposite bets cancel)
  x coin factor                              per coin
  x correlation factor                       one for the portfolio
  x max drawdown factor                      one for the portfolio, from the accepted fall
  x account / number of coins
  = the coin's target, rounded to Kraken's unit
```
Four multipliers after the forecast and the weight: two per coin (the position volatility factor, the coin factor), two
for the portfolio (the correlation factor, the max drawdown factor).

## The multipliers
**1. Position volatility factor** (per strategy and coin; changes every bar)
- **What it does:** a calm coin gets a bigger position, a wild coin a smaller one, so every position carries the same
  risk: at forecast 10, 2 % a day (38.2 % a year).
- **Formula:** 38.2 % ÷ the coin's yearly volatility, measured on the strategy's last 60 bars; the position (forecast ÷
  10 × this factor) capped at 2.
- **Example:** BTC moves 38 % a year: factor 1.0. ADA moves 67 % a year: factor 0.57.
- **Computed again:** by itself, at every bar (the engine's `strategies.sizing`).

**2. Coin factor** (one per coin; a fixed number of the portfolio version)
- **What it does:** all the strategies on a coin together move less than the target (few of them hold at once, with
  small weights), so this brings the coin up to the reference daily volatility.
- **Formula:** the reference daily volatility ÷ the coin's daily volatility, measured on its combined return (all its
  strategies, at their weights) on its active days, over the version's research history.
- **Example:** a coin moves 0.82 % a day with all its strategies; the reference is 1.05 %: coin factor 1.05 ÷ 0.82 =
  **1.28** (v8: 0.77 for DOGE to 1.53 for TAO).
- **Computed again:** when the portfolio's strategies or weights change (a new version), for every coin; when a coin is
  added, for that coin.

**3. Correlation factor** (one for the portfolio; a fixed number)
- **What it does:** coins partly cancel each other, so the portfolio moves less than one coin; this brings the whole
  portfolio back to the reference daily volatility.
- **Formula:** the coins' average daily volatility (after their coin factors) ÷ the portfolio's daily volatility (the
  coins averaged day by day), over the same history.
- **Example:** each coin moves 0.84 % a day, the portfolio 0.52 %: correlation factor 0.84 ÷ 0.52 = **1.61** (coins
  moving as one would give 1; 25 independent coins, √25 = 5).
- **Computed again:** when the portfolio's strategies or weights change, or the list of coins changes (added or
  removed), or the coin factors change.

**4. Max drawdown factor** (one for the portfolio; from the worst fall the operator accepts; the operator,
2026-12-07: "I would change lever 4 to max drawdown factor. Indeed, that's the goal")
- **What it does:** sets the portfolio's risk from the worst fall the operator accepts, instead of a number chosen by
  hand. Factors 2 and 3 bring every coin and the portfolio to one reference daily volatility; this one scales that to
  the accepted fall.
- **Formula:** the accepted worst fall ÷ (2 × the portfolio's worst fall over its research history, at factors 2 and
  3, on the coins traded). The 2 is the planning margin: on the coins no step had used (the final test) the worst fall
  was 1.7 times the research's.
- **Example:** accepted 40 %; v8 on its 25 coins at factors 2 and 3 fell at worst 15.3 %: 40 ÷ (2 × 15.3) = **1.31**.
- **Computed again:** when the portfolio's strategies or weights change, the list of coins changes, or the accepted
  fall changes.
- It is written in the bot's portfolio file as `size` (`live_preparation/03_size.md`), the mechanism already built.

**For one coin:** position = the strategies' combined position (each already scaled by factor 1) × coin factor (1.28)
× correlation factor (1.61) × max drawdown factor (1.31).

**The reference daily volatility:** the daily volatility factors 2 and 3 bring each coin and the portfolio to: 1.05 % a
day (20 % a year). It is a unit, not the risk taken: factor 4 sets the risk from the accepted fall.

**Active day** (of a coin): a day at least one of its strategies holds a position at the previous close.

## When each multiplier is computed again
| Multiplier | Depends on | Computed again when | By |
|---|---|---|---|
| Position volatility factor | the coin's recent prices | every bar, by itself (no decision) | the strategy, in the engine |
| Coin factor | the coin's strategies and their weights, the coin's history | **the list of strategies or their weights changes** (a new portfolio version); **a coin is added** (its own factor only) | the version's build (step 10: `orchestration/combine/helper/sizing.py`, `sizing.json`) |
| Correlation factor | how the coins' combined returns move together | **the list of strategies or their weights changes**, **or the list of coins changes** (added or removed); the coin factors change | the version's build (step 10), and again when the bot's coins are chosen |
| Max drawdown factor | the accepted fall, the portfolio's worst fall at factors 2 and 3 on the coins traded | **the list of strategies or their weights changes**, **the list of coins changes**, or **the accepted fall changes** | the version's build (on its coins), and again when the bot's coins are chosen |

| Change | Coin factor | Correlation factor | Max drawdown factor |
|---|---|---|---|
| Strategies or weights change (a new version) | all coins | yes | yes |
| A coin added | that coin only | yes | yes |
| A coin removed | none | yes | yes |
| The accepted fall changes | none | no | yes |
| Nothing changes but time | none (the factors are fixed numbers of the version) | none | none |

**A coin with no research history** (e.g. a final coin): its coin factor is the median of the others.
**Where it is computed** (one place): `orchestration/combine/helper/sizing.py`: `factors` measures the three factors;
the worst fall at given factors is its `fall_at_factors` (the same `combined`, `at_coin_factors` and `worst_fall` that
`factors` uses), which `common/portfolio_book.py` (`Book.at_factors`) calls for the judge and the replay (since
2026-12-11; before, the Book kept a copy).
**Why this cannot leak:** each factor reads only volatilities, never whether a strategy or a coin earned; in the live
bot they are fixed numbers measured on past records.

## What was tried and not kept (topic 66)
- Scaling the combined forecast to an average absolute value of 10: on strategies that speak rarely, about 5 % a day,
  not 2 %.
- Weights per box, a risk factor per strategy, and the coin's money shared among the strategies holding: no gain, or a
  loss, at equal risk.
- (Sharing among the strategies holding is to be measured again after rounding to Kraken's units: topic 66, "The next
  question".)
