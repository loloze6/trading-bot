# Reasoning campaign fourth_20261211: report

- Stopped: challenge on H003: its helper failed (exit 1): challenge: H003: two unreadable answers (redo.spec.measure: 'points' is not one of ['mean', 'sharpe', 'calmar', 'worst_fall', 'return', 'share_of_losses', 'best_gain', 'kept']; redo.spec.split: 'box' is not one of ['period', 'year', 'window', 'market', 'market_regime', 'coin_regime', 'strategy', 'co.
- Turns: 2; step calls: 7; cost: 1.00 USD.
- Portfolio: the live portfolio (default).
- It changes nothing that trades: the changes below go to the operator.

## The hypotheses

| Id | Parent | Aspect | Status | Tests (verdict, challenge) | Statement | Latest reading |
|---|---|---|---|---|---|---|
| H001 | - | regime | research direction | H001: pipeline | In the rising calm state the portfolio's longs carried the largest loss of its deepest falls, in all 5 of 5 falls, mostly in sharp 2-to-7-day breaks (falls 3, 4 and 5); a new strategy that goes short or stays out when a calm rise breaks would earn where the portfolio loses, because calm rises in crypto end in fast drops that a slower long trend cannot leave in time. | - |
| H002 | - | regime | research direction | H002: pipeline | In the choppy calm state the portfolio's longs lose heavily (-17.57 points in its falls, -136.2 on its days of loss), while its shorts there beat holding; a new mean-reversion strategy that sells strength inside a calm range would earn where those longs lose, because a range without trend pays for fading its edges. | - |
| H003 | - | regime | open | H003: comparison, supported, not challenged | In the falling calm state the portfolio's longs lost 8.27 points in its falls while its shorts gained 2.71; a new short-side strategy built for slow calm declines would earn when those longs lose, because a calm decline is an orderly trend that a short can hold. | E1 met. Falling calm, short: fall 1 +1.456, fall 2 +1.253. Falls 3, 4 and 5 have no falling calm cell. So 2 of 5 falls are above 0 (at least 2 needed) and none is below 0. Holding summed over the falling calm cells is −66.231 − 44.164 − 38.601 − 34.230 = −183.226, which is below 0. E2 not met: no short cell is below 0, and the holding sum is not 0 or above. E3 not met, because E1 is met. What the result shows: on falling calm days inside the falls, the held shorts earned while holding lost. Fall 1 had 242 short days over 14 episodes; fall 2 had 4 days in 1 episode. The shorts offset only part of the longs: +1.456 against −3.031 in fall 1, and +1.253 against −5.238 in fall 2. In net points, held shorts made about 2.7 against the longs' 8.3 lost there. What it does not show: the state appears in only 2 of the 5 falls, so this is 2 cases, and fall 2 holds just 4 days. Falls 3 to 5 are short breaks labelled rising calm, choppy or unknown, so this direction cannot cover them. Outside the falls, holding on falling calm days earned +249.7 on long days and +149.6 on short days. The label alone does not foretell a decline (P8): a short held through every falling calm day would have lost there, although the held shorts made +12.84. No significance test was run. There is one setting, and 16,172 coin-days carry no regime label. |
| H004 | - | regime | open | none yet | The unlabelled state (coin-days without a regime, mostly early history of the younger coins) is the largest source of the portfolio's loss days, carried by longs; a new strategy for a coin's first period of trading, short or flat, could earn there because young coins drift down after listing. | - |
| H005 | - | portfolio | open | none yet | The portfolio's falls are carried by two trend strategies that move with it (correlation 0.82 and 0.74) and lead the loss in every one of the 5 deepest falls; it lacks a counterweight, and a new strategy whose daily correlation with the portfolio stays below 0.2 and that earns in its falls would cut the fall more than it cuts the return. | - |
| H006 | - | portfolio | open | none yet | The portfolio's side in its deepest falls is almost all long (the long side carries every state's loss), and it holds few strategies that are short by nature; a new short-only strategy would add the side it lacks where it loses. | - |
| H007 | - | market | open | none yet | In down windows the market falls (holding -0.002041 a day) while the portfolio barely earns (0.0002955 a day); the down move is an opportunity a dedicated short strategy could take, earning when the portfolio's longs lose. | - |
| H008 | - | market | open | none yet | Since 2025 the portfolio earns nothing (2025 -0.0046, 2026 -0.0042) through its longest and still unrecovered fall, while 10 of its 15 strategies are trend; if the trend effect has weakened in recent prices, new strategies on a source whose effect persists would strengthen it. | - |
| H009 | - | information | open | none yet | The short falls (2 to 7 days) hit nearly all coins at once, yet every strategy reads only its own coin; reading the leading coin (BTC) would let a new strategy step aside or go short on an altcoin as a market-wide break starts, when the portfolio's longs lose. | - |
| H010 | - | information | open | none yet | Funding rates on disk (AVAX, SOL, from 2023-11) are dropped, yet crowded longs show up in funding before sharp drops; a new strategy reading funding could short or stay out of crowded longs during the portfolio's longest fall. | - |
| H011 | - | information | open | none yet | The breaks that open the short falls happen within a day, and the strategies decide on daily bars; a new strategy reading the hourly or 4-hour bars (on disk, live) could exit or short within the first hours of a break, before the daily long side takes the loss. | - |
| H012 | - | ideas | open | none yet | The research has proposed only trend, reversal and seasonality ideas; a volatility-expansion idea, trading the break out of a calm state in either direction, would earn on the moves where the calm-state longs lose. | - |
| H013 | - | ideas | open | none yet | No held idea uses volume as its source (volume read by 30 components against 160 for price); a volume-exhaustion idea, shorting a rise made on fading volume, could earn in the rising calm state where the longs lose. | - |
| H014 | - | ideas | open | none yet | A brief for a short-horizon crash-short idea (enter short after a daily drop beyond twice the coin's recent range in a calm state, hold days) would give the research a strategy that earns in the 2-to-7-day falls where every held trend strategy loses together. | - |
| H015 | H003 | regime | waiting for its parent | none yet | In the falling calm state during the portfolio's deep, slow falls, its longs lose (−3.03 in fall 1 over 14 episodes, −5.24 in fall 2) while holding the same coins falls far more (−66.2 and −38.6); the research should look for a short-side strategy, read on price (and the market's own trend), that holds a short through orderly calm declines once a coin's decline is confirmed and steps aside when calm falling days revert up, because such a strategy earns when the portfolio's long side loses there and moves apart from its trend longs. | - |

## The aspects of the layer's frame (`common/hypothesis.md`, "What the reasoning layer writes")

An aspect with no verdict is **not tested**: it is a next thing to test, never a conclusion.

| Aspect | Verdicts | State |
|---|---|---|
| market | 0 | not tested: H007 open, H008 open; next: its turn |
| regime | 1 | tested (1 supported) |
| information | 0 | not tested: H009 open, H010 open, H011 open; next: its turn |
| ideas | 0 | not tested: H012 open, H013 open, H014 open; next: its turn |
| portfolio | 0 | not tested: H005 open, H006 open; next: its turn |

Tested: 1 of 5 (regime). Not tested: 4 (market, information, ideas, portfolio).

## The hypotheses out of the frame (R4: a rule of the workflow or a change of the portfolio; never tested by the layer)

None.

## The information requests (`common/information.md`)

None.

## The cost

| Step | Calls | USD | Seconds |
|---|---|---|---|
| diagnosis | 1 | 0.53 | 277.5 |
| plan_test | 3 | 0.28 | 44.5 |
| comparison | 1 | 0.00 | 12.0 |
| read_test | 1 | 0.20 | 21.2 |
| challenge | 1 | 0.00 | 59.1 |
| all | 7 | 1.00 | 414.2 |

## The research directions, ranked (`common/direction.md`; the rule: `common/reasoning_cycle.md`)

Ranked by the gap size (`common/portfolio_gap.md`): the portfolio's loss in points over its deepest falls in the direction's market state, carried by the sides other than the direction's own, written by code from the diagnosis; largest first; a direction with no box after them, "size not measured". Each is one `run_brief` call (its file in `directions/`).

| Rank | Hypothesis | Gap (points) | Box | Information | Theme | Evidence |
|---|---|---|---|---|---|---|
| 1 | H001 (from the diagnosis) | 24.38 | rising calm, short | price | When a coin has been rising quietly and then closes below its recent lows, the quiet rise is over. The buyers who rode the calm trend sell together, and the price drops fast over the next few days, faster than a slow trend-follower can leave. This strategy is wanted for the times the portfolio loses: its longs carried the largest loss in rising calm days in every one of its deepest falls. A short taken at that break would earn while those longs give back. The theory is wrong if, after such breaks in a calm rise, prices fall no more than on any other calm rising day, or recover as often as they keep falling, or the drop shows on only a few coins or a few episodes. Why it would strengthen the portfolio: Over its 5 deepest falls the portfolio lost 24.11 points of return in rising calm markets (lost in 5 of 5 falls; points by the side it held: flat -1.75, long -22.63, short +0.26); a short strategy there could offset 24.38 of them (the sides other than its own). A strategy found here helps only if it earns when the portfolio loses, or moves apart from the strategies it holds; one that falls with them does not. | Over its 5 deepest falls the portfolio lost 24.11 points of return in rising calm markets (lost in 5 of 5 falls; points by the side it held: flat -1.75, long -22.63, short +0.26); a short strategy there could offset 24.38 of them (the sides other than its own). |
| 2 | H002 (from the diagnosis) | 17.82 | choppy calm, short | price | When a coin has no trend and moves quietly, its price wanders inside a range and returns from the edges more often than it breaks out. Selling a coin after it has risen to the top of such a quiet range should earn as the price falls back toward the middle. This matters because these quiet, trendless days are where the portfolio's longs lose most, in its deepest falls and on its days of loss. A strategy that sells strength there would earn when the portfolio loses, and would move apart from the long-holding strategies it already holds. The theory is wrong if selling near the top of a quiet range earns no more than selling at any other moment on the same coins and days. It is also wrong if the price tends to keep climbing past the edge, so that the quiet range breaks upward more often than it holds. Why it would strengthen the portfolio: Over its 5 deepest falls the portfolio lost 17.52 points of return in choppy calm markets (lost in 3 of 5 falls; points by the side it held: flat -0.25, long -17.57, short +0.31); a short strategy there could offset 17.82 of them (the sides other than its own). A strategy found here helps only if it earns when the portfolio loses, or moves apart from the strategies it holds; one that falls with them does not. | Over its 5 deepest falls the portfolio lost 17.52 points of return in choppy calm markets (lost in 3 of 5 falls; points by the side it held: flat -0.25, long -17.57, short +0.31); a short strategy there could offset 17.82 of them (the sides other than its own). |

The commands (`VENV_PYTHON`: the pinned venv):

1. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run fourth_20261211_h001_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/cycle/fourth_20261211_run/directions/H001.theme.txt)" --data-use 2 --target-box "rising calm, short"`
2. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run fourth_20261211_h002_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/cycle/fourth_20261211_run/directions/H002.theme.txt)" --data-use 2 --target-box "choppy calm, short"`

Directions waiting for their parent's verdict: H015 (parent H003).
