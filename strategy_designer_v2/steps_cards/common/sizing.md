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
  x position volatility scaling              per strategy and coin, every bar
  x weight                                   per strategy (portfolio rule 5)
  = the strategy's allocation of the coin's money
summed over the coin's strategies (opposite bets cancel)
  x coin factor                              per coin
  x correlation factor                       one for the portfolio
  x size                                     one for the portfolio, the operator's lever
  x account / number of coins
  = the coin's target, rounded to Kraken's unit
```
Four multipliers after the forecast and the weight: two per coin (the position volatility scaling, the coin factor), one
for the portfolio (the correlation factor), and the operator's size.

## The multipliers
| Name | Business definition | Formula | Example (v8) |
|---|---|---|---|
| **Position volatility scaling** | a strategy's position on a coin, at forecast 10, moves the strategy's daily target (2 % a day, 38.2 % a year) whatever the coin's own volatility | 38.2 % ÷ the coin's yearly volatility over the strategy's last 60 days (in its own bars), the allocation capped at 2 | BTC at 38 % a year: 1.0; ADA at 67 %: 0.57 |
| **Coin factor** | a coin's combined position, all its strategies together, moves the portfolio's daily target on the days it holds a position | the portfolio's daily target ÷ the coin's daily volatility of its combined return on its active days | 0.77 (DOGE) to 1.53 (TAO); median 1.28 |
| **Correlation factor** | the portfolio moves the same daily target as each coin, although the coins do not move together | the coins' average daily volatility (after their coin factors) ÷ the portfolio's daily volatility | 1.61 (independent coins would give √25 = 5; coins moving as one, 1) |
| **Size** | the operator's lever on the whole portfolio, for a decision the measures do not make (e.g. half the risk for a cautious start) | a number the operator writes; 1 = the risk the factors give | 1 |

**The portfolio's daily target:** the daily volatility the operator chooses for the portfolio; with the planning rule
"worst fall ≈ 2 × yearly volatility", a 40 % accepted fall gives 20 % a year, 1.05 % a day (the operator, 2026-12-06:
"40 % lose at worst"; to be confirmed).

**Active day** (of a coin): a day at least one of its strategies holds a position at the previous close.

## When each multiplier is computed again
| Multiplier | Depends on | Computed again when | By |
|---|---|---|---|
| Position volatility scaling | the coin's recent prices | every bar, by itself (no decision) | the strategy, in the engine |
| Coin factor | the coin's strategies and their weights, the coin's history, the daily target | **the list of strategies or their weights changes** (a new portfolio version); **a coin is added** (its own factor only); the daily target changes | the version's build (step 10) |
| Correlation factor | how the coins' combined returns move together | **the list of strategies or their weights changes**, **or the list of coins changes** (added or removed); the coin factors change | the version's build (step 10), and again when the bot's coins are chosen |
| Size | the operator | the operator decides | the operator |

| Change | Coin factor | Correlation factor |
|---|---|---|
| Strategies or weights change (a new version) | all coins | yes |
| A coin added | that coin only | yes |
| A coin removed | none | yes |
| The daily target changes | all coins (in proportion) | no |
| Nothing changes but time | none (the factors are fixed numbers of the version) | none |

**A coin with no research history** (e.g. a final coin): its coin factor is the median of the others.
**Why this cannot leak:** each factor reads only volatilities, never whether a strategy or a coin earned; in the live
bot they are fixed numbers measured on past records.

## What was tried and not kept (topic 66)
- Scaling the combined forecast to an average absolute value of 10: on strategies that speak rarely, about 5 % a day,
  not 2 %.
- Weights per box, a risk factor per strategy, and the coin's money shared among the strategies holding: no gain, or a
  loss, at equal risk.
- (Sharing among the strategies holding is to be measured again after rounding to Kraken's units: topic 66, "The next
  question".)
