# Topic 67: forecast range analysis, and progressive entry against allocation steps

Status: **dispatched 2026-12-07** to its own session (the operator: "Note it is not really about weak forecast paying or
not, but forecast range analysis and comparison of transitional entry VS allocation steps"); parked before
("mark it and extend it with the observation we can do on portfolio JSON and forecasts analyzer"); no result of that session on this branch (no run record, no `67_review/`)  
Where: the strategies' forecasts and the portfolio's sizing (`../common/sizing.md`, topic 66)  
Opened: 2026-12-07, by the operator, from the rounding measure of topic 66 (`../runs/f5_sizing/rounding.json`)

## Question
**Would a forecast analysis step, reading each forecast range's results (per strategy, per coin, per portfolio), help the
research and the portfolio, at which granularity, and do positions that follow the forecast progressively earn more than
positions set in allocation steps?**

(The first question, "do weak forecasts pay?", is one case of it: the range near 0.)

## The words
| Word | Meaning |
|---|---|
| **Weak forecast** | a forecast near 0 (e.g. between −5 and +5 on the ±20 scale; average absolute 10 when a strategy speaks) |
| **Small position** | a coin's position well below its normal position (`../common/sizing.md`; e.g. below a third of it) |
| **Dead zone** | a rule that sets a position to 0 when it is below a threshold, the same for every coin |
| **Forecast range** | a bin of the forecast at entry (below −15, −15 to −10, … , 10 to 15, above 15), as `forecast_analyzer.py` bins it |
| **Progressive entry** | the position follows the forecast continuously (today: allocation = forecast ÷ 10 × the volatility factor) |
| **Allocation steps** | the position takes a few set levels (e.g. 0, half, full) by forecast range; rounding to Kraken units is a crude case |

## Seen (2026-12-07)
Rounding positions to whole Kraken units drops the small ones. On v8 (25 coins, 20 % a year, rule 5 weights):

| | No rounding | 100 USD (37 % of held coin-days rounded to 0) |
|---|---|---|
| Sharpe | 2.07 | 2.14 |
| Yearly return | +41.4 % | +40.8 % |
| Worst fall | 15.6 % | 14.7 % |

Dropping the small positions lowered the risk more than the return.

Caution:
- The gap is within noise (over 10 years a Sharpe is known to about ±0.3).
- Rounding is a crude filter: it also rounds some positions up, and it hits the coins with big units most.
- No fees are counted.

Already in the research: three of v8's strategies (011-01, 018-05, 030-03) damp their weak forecasts with `signed_power`,
a soft dead zone (`trading-bot/strategies/registry.py`).

## Why it matters
- If weak forecasts carry no edge, a dead zone would raise the Sharpe and solve the small-order problem by design: no
  position too small to place.
- If they do carry edge, positions in proportion to the forecast stay, and rounding is a cost to keep small (topic 66:
  at least about 3 Kraken units in a normal position).

## What to measure (three observations, then one test)
1. **The forecast analyzer** (`trading-bot/performance/forecast_analyzer.py`):
   - what it does: groups a backtest's trades by their forecast at entry, in bins (below −15, −15 to −10, … , 10 to
     15, above 15), and gives each bin's accuracy and return;
   - run on v8's 15 strategies, it would show, per strategy, whether the trades opened on forecasts between −5 and +5
     earn after costs.
2. **The portfolio's files** (the bot's run folder: `portfolio.json`, `scales.csv`, `coins.csv`, and the research's
   common records with each coin-day's position):
   - bin each coin-day by its combined position (as a share of the normal position);
   - give each bin's return per unit of position and its share of the portfolio's return and risk;
   - this is the portfolio's view, after the strategies are added up per coin.
3. **The forecasts' distribution** (`forecast_distribution.csv` in each record's windows): how much of each strategy's
   time is spent at weak forecasts.
4. **Then the test, if the observations point to it:** a dead zone at several thresholds (0, a sixth, a third, a half
   of the normal position), the same for every coin, at equal risk (20 % a year), on v8. The decision rests on whether
   the weak bins earn (observations 1 and 2), not on the best threshold's Sharpe: choosing the threshold that scores
   best would fit the history.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Observations 1 to 3 first, then the test only if they show weak forecasts not paying | the decision on a reason, not on a score | about an hour of measures |
| B. The dead-zone test directly | fast | a threshold picked on the same history |

Recommended: A.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-07 | Parked, extended with the observations on the portfolio's files and the forecast analyzer | the operator | | |

## Status and next
Parked until the operator reopens it, after the sizing work (topic 66; F8).
