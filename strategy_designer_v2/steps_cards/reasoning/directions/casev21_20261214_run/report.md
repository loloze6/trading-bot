# Research directions, campaign casev21_20261214

Portfolio: `strategy_designer_v2/steps_cards/runs/reasoning_layer_v2_test/portfolios/v21_24coins.json`. Written 2026-12-14T01:09:46Z. Stopped: no rejected hypothesis left to answer. Model calls: 0.4836 USD. Seed of the draw: 20261214.

## The research directions, ranked (expected gain drawn: chance x what a find adds, in points)

| Rank | Hypothesis | Box | Position | Expected gain (draw) | Chance | Gain drawn | Bar |
|---|---|---|---|---|---|---|---|
| 1 | H001 | choppy calm, long | both ways | +0.020 | 0.135 | +0.15 | In choppy calm, long, the strategies the portfolio holds make +65.04 points the rest of the time and -16.77 points in its 5 deepest falls (lost in 3 of them), carried by 14 held strategies. |
| 2 | H005 | rising agitated, short | rise without cost | +0.000 | 0.000 | +0.62 | In rising agitated, short, the strategies the portfolio holds make -3.91 points the rest of the time and +0.04 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 3 | H006 | choppy agitated, short | rise without cost | +0.000 | 0.000 | +0.62 | In choppy agitated, short, the strategies the portfolio holds make +0.67 points the rest of the time and +0.60 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 4 | H002 | falling calm, long | hedge | -0.001 | 0.000 | -3.35 | In falling calm, long, the strategies the portfolio holds make +41.77 points the rest of the time and -7.62 points in its 5 deepest falls (lost in 2 of them), carried by 14 held strategies. |
| 5 | H004 | rising agitated, long | rise without cost | -0.002 | 0.007 | -0.24 | In rising agitated, long, the strategies the portfolio holds make +78.23 points the rest of the time and -3.44 points in its 5 deepest falls (lost in 2 of them), carried by 12 held strategies. |
| 6 | H003 | choppy agitated, long | both ways | -0.003 | 0.007 | -0.52 | In choppy agitated, long, the strategies the portfolio holds make +26.70 points the rest of the time and -3.58 points in its 5 deepest falls (lost in 2 of them), carried by 13 held strategies. |
| 7 | H007 | rising calm, long | rise with cost | -0.284 | 0.127 | -2.23 | In rising calm, long, the strategies the portfolio holds make +90.43 points the rest of the time and -19.70 points in its 5 deepest falls (lost in 5 of them), carried by 14 held strategies. |

The commands (`VENV_PYTHON`: the pinned venv):

1. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h001_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H001.theme.txt)" --data-use 2 --target-box "choppy calm, long"`
2. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h005_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H005.theme.txt)" --data-use 2 --target-box "rising agitated, short"`
3. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h006_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H006.theme.txt)" --data-use 2 --target-box "choppy agitated, short"`
4. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h002_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H002.theme.txt)" --data-use 2 --target-box "falling calm, long"`
5. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h004_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H004.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
6. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h003_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H003.theme.txt)" --data-use 2 --target-box "choppy agitated, long"`
7. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev21_20261214_h007_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev21_20261214_run/H007.theme.txt)" --data-use 2 --target-box "rising calm, long"`

## Every hypothesis

| Id | Parent | Position | Box | Status | Statement |
|---|---|---|---|---|---|
| H001 |  | both ways | choppy calm, long | research direction | The portfolio lacks a long strategy that buys the lower edge of quiet sideways ranges and sells into the middle of the range; it would earn in the ranges of the rest of the time and in the range days inside the falls, which raises the return at the accepted fall. |
| H002 |  | hedge | falling calm, long | research direction | The portfolio lacks a long strategy that trades only the rebound after a washout in a slow decline (several down days in a row ending in a heavy-volume capitulation day); it would earn mainly when the portfolio is falling and stay quiet otherwise, cutting the depth that sets the size. |
| H003 |  | both ways | choppy agitated, long | research direction | The portfolio lacks a long strategy that buys sharp panic drops inside volatile sideways markets and exits on the snapback; such drops come both inside and outside the portfolio's falls, so it would add return on both terms. |
| H004 |  | rise without cost | rising agitated, long | research direction | The portfolio lacks a long breakout-continuation strategy for volatile uptrends, where it falls far behind holding; this state is rare inside its falls, so the return it earns would come with almost no cost to the worst fall. |
| H005 |  | rise without cost | rising agitated, short | research direction | The portfolio lacks a short strategy that fades exhaustion at the end of volatile run-ups (vertical moves on climactic volume); the shorts it holds lose in this state, which is rare inside its falls, so a profitable one would add return at no cost to the worst fall. |
| H006 |  | rise without cost | choppy agitated, short | research direction | The portfolio lacks a short strategy that sells sharp spikes in volatile sideways markets and covers on the return to the range; this state is rarer inside its falls than outside, so its return would come with little cost to the worst fall. |
| H007 |  | rise with cost | rising calm, long | research direction | The portfolio lacks a long strategy that holds through quiet steady uptrends, where it stays flat or captures a small part of what holding earns; it would add large return the rest of the time, and it helps as long as that return is larger than what it adds to the falls. |
| H008 |  | hedge | falling agitated, long | needs information | The portfolio lacks a long strategy that buys only the snapback after forced-liquidation cascades in violent declines; it would earn in the sharp lows inside the portfolio's falls and rarely trade otherwise, cutting the loss there. |

## The draw, by box

| Box | Tried | Finds | Chance drawn | Gain drawn (from) | Expected |
|---|---|---|---|---|---|
| falling agitated, long | 84 | 4 | 0.060 | +0.62 (the box's finds) | +0.037 |
| choppy calm, long | 36 | 3 | 0.135 | +0.15 (the box's finds) | +0.020 |
| rising agitated, short | 26 | 0 | 0.000 | +0.62 (every box's finds) | +0.000 |
| rising calm, short | 43 | 0 | 0.000 | -3.35 (every box's finds) | -0.000 |
| choppy calm, short | 22 | 0 | 0.000 | -2.37 (every box's finds) | -0.000 |
| choppy agitated, short | 20 | 0 | 0.000 | +0.62 (every box's finds) | +0.000 |
| falling calm, short | 45 | 0 | 0.000 | -1.82 (every box's finds) | -0.000 |
| falling agitated, short | 59 | 0 | 0.000 | +0.15 (every box's finds) | +0.000 |
| falling calm, long | 16 | 0 | 0.000 | -3.35 (every box's finds) | -0.001 |
| rising agitated, long | 63 | 1 | 0.007 | -0.24 (the box's finds) | -0.002 |
| choppy agitated, long | 38 | 1 | 0.007 | -0.52 (the box's finds) | -0.003 |
| rising calm, long | 67 | 12 | 0.127 | -2.23 (the box's finds) | -0.284 |
