# Topic 75: the why's costs path (fees and slippage)

Status: open  
Where: the reasoning layer's why (`reasoning/why/`), its level-1 source "costs and within-day"  
Opened: 2026-12-16, by the designer, from the operator's design of the why's chains ("Cost: fees are creating the loss -
not trade results ... Why? Because fees ratio is too high compared to trade benefits. Why? Because we are having too many
trade volume. Why? Because strategy forecast is far too volatile. Need: finding a strategy that creating less volatile
forecast") and the review that followed ("if the fee branch is reached it would stop at the need (or how maybe with
identification of the strategy to remediate)").

## Question
**When the costs carry the portfolio's loss, what does the why measure, and where does the chain stop?**

## Seen
- Today level 1 splits the loss into the side held, the coins chosen and "costs and within-day"; when the costs carry
  the largest loss, the chain stops at once ("hypothesis"). On v8, v14, v21, v24 the side held carries it.
- The position the bot trades is forecast / 10 x (target volatility / realised volatility), held for a holding period,
  traded when the change passes the gate (0.2): turnover comes from four sources (the forecast changing, the volatility
  rescaling, the end of a holding period, the trade gate).
- A new strategy cannot reduce the fees the held ones pay: it only adds its own. The remedy is a variant of a held
  strategy (topic 73).

## The design agreed (2026-12-16)
| Level | Measure |
|---|---|
| loss source | the costs: fees and slippage (slippage kept: it grows with volume as fees do); the trading within the day moves to the trades' result |
| how it arises | costs / gross gain, then the turnover |
| decision part | the turnover split by its source: forecast change, volatility rescaling, holding period's end, trade gate |
| need | the fees paid, smaller (points) |
| direction | names the held strategies paying the most; the fix is a variant of them (topic 73), not a new strategy |

## Status and next
Not built. Reopen when a portfolio's why reaches the costs source, or with topic 73.

## Links
`reasoning/why/card.md`; topic 73; topic 72.
