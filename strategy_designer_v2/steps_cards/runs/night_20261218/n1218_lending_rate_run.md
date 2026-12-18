# n1218_lending_rate_run: the dollar lending rate (Bitfinex, `bitfinex_usd_lending`, `LendingRateLevelComponent`)

Branch `n1218_lending_rate_run` (from `night20261218-data-on-market-raw`). Started 05:49 UTC, stopped 06:39 UTC with "no candidate left"; 5.10 of the 20 USD budget spent. (The first launch, about 03:36, left no files: the container was reset.) No code, prompt, card or rule changed.

## The brief (133_leverage-cost-decides-fall-continuation, quoted from step 1)
> The dollar lending rate on margin is the price traders pay for leverage, and it shows how much borrowed long money sits in the market. When the rate is high against its own past, many traders are long on borrowed dollars... a coin's own fall is likely the start of forced deleveraging... So the theory is this: the cost of leverage decides whether a coin's own fall continues or reverses. Expensive leverage turns falls into continuations, and cheap leverage turns them into rebounds.

Outcome tested: the coin's own 5-day move after a 3-day fall. 12 coins, daily bars, data use 2, windows research_2016 (32 windows; 12 to 29 run per coin; the series starts 2016-07-31, ~9.6 years).

## Counts
| | |
|---|---|
| Ideas tested | 2 of 3 written (133-01, 133-02); the third (133-01.a1, step 7 follow-up) stopped at step 3 "missing components" |
| Ideas that really read the series | 2 of 2 (plans use LendingRateLevelComponent; config has `aux_feeds: bitfinex_usd_lending`) |
| Step 5 | 133-01: not observable (0 cases); 133-02: mismatch (61 % of active bars in the plan's situation, 90 % needed) |
| Step 6 | both "not profitable enough" |
| Real and paying | 0 |

| Idea | One line | Step 5 | Step 6 | Box / common record |
|---|---|---|---|---|
| 133-01_expensive-leverage-fall-continues_1d | short a 3-day fall when the rate is above its 90-day mean | not observable | Sharpe 0, Calmar 0 (failed 6 rules) | none |
| 133-02_cheap-leverage-fall-rebounds_1d | long a 3-day fall when the rate is below its 90-day mean | mismatch | Sharpe 0.319, minus holding's -0.634, Calmar 0.104 (needs 0.75), yearly +4.4 % over 9.59 years | none |
| 133-01.a1_leverage-cost-continuation-more-coins | follow-up of 133-01 | step 3: missing-components | - | none |

## Years tested
Daily series from 2016-07-31 to 2026-12-16. Coins' own history limits each test: BCH 26 windows, ZEC 28, XMR 28, ETH 29*, BTC 29*, ATOM 21, TRX 18, CRV 17, FIL 16, GRT 16, DOGE 19, LDO 12 (of 32). (*3 windows not run: dates not fetched.) 133-02 covered 9.59 years in step 6.

## Components built
One wish, LendingRateRelativeToPastComponent (rate over its own 90-day mean): **cannot build, no answer passed the checks after 3 attempts** (1.51 USD). Nothing to commit in trading-bot/.

## USD by step (total 5.10)
Steps 1+2 about 0.55; step 3 0.57 (0.19, 0.26, 0.11); step 5 0.70 (0.47, 0.23); step 7 1.26 (0.66, 0.61); components 1.51; step 4 and 6 cost 0 (code).

## Failures and problems
- **133-01 made 0 trades in every window of every coin.** The plan reads the series (rate standardised over 90 days >= 10, 3-day fall < 0) and step 5 says the situation matches 100 % of active bars, but there are no active bars. Cause not found; a suspect is that the forecast (mean of fall depth, negated rate z, +10) sits at about 0 or the rate-above-mean veto is almost never open; to check, not tested here.
- **133-02 mismatch:** the book is in position 73 % of the days of the regime ("none named: every day"), against a situation that should be rarer; the plan's veto does not confine the forecast to rate-low-and-falling days.
- Discovery 133-02.g1 was already an indexed brief (040): not re-run.
- Mechanism: the series read correctly in both plans (daily value lagged one day, units percent a year). The rate stays in a narrow band (about 0.0003 to 0.0004 a day recently), so a threshold at "mean" is crossed often; nothing wrong seen in the feed itself.

## Reading
1. The series is readable end to end (brief, ideas, plans, backtest all use it); the test spans up to 9.6 years.
2. Neither idea shows an edge: the one that traded (long after a fall in cheap leverage) earns +4.4 % a year and does worse than holding.
3. The short idea never traded: a plan or engine defect to find, so the "expensive leverage" side is untested, not refuted.
4. The step 7 follow-up wanted a relative-to-past component; the components step could not build it in 3 attempts.
5. 14.9 USD of budget is unused because the queue emptied; more ideas need a new brief or a fix of the 133-01 plan.
