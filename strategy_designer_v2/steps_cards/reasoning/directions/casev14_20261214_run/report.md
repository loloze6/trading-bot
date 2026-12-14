# Research directions, campaign casev14_20261214

Portfolio: `strategy_designer_v2/steps_cards/runs/reasoning_layer_v2_test/portfolios/v14_24coins.json`. Written 2026-12-14T01:08:56Z. Stopped: no rejected hypothesis left to answer. Model calls: 0.4861 USD. Seed of the draw: 20261214.

## The research directions, ranked (expected gain drawn: chance x what a find adds, in points)

| Rank | Hypothesis | Box | Position | Expected gain (draw) | Chance | Gain drawn | Bar |
|---|---|---|---|---|---|---|---|
| 1 | H004 | rising agitated, long | hedge | +0.003 | 0.007 | +0.39 | In rising agitated, long, the strategies the portfolio holds make +86.81 points the rest of the time and -4.11 points in its 5 deepest falls (lost in 2 of them), carried by 11 held strategies. |
| 2 | H005 | rising agitated, long | rise without cost | +0.003 | 0.007 | +0.39 | In rising agitated, long, the strategies the portfolio holds make +86.81 points the rest of the time and -4.11 points in its 5 deepest falls (lost in 2 of them), carried by 11 held strategies. |
| 3 | H006 | rising agitated, short | rise without cost | +0.001 | 0.000 | +1.17 | In rising agitated, short, the strategies the portfolio holds make -3.56 points the rest of the time and +0.04 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 4 | H007 | choppy agitated, short | rise without cost | +0.000 | 0.000 | +1.17 | In choppy agitated, short, the strategies the portfolio holds make +0.80 points the rest of the time and +0.63 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 5 | H003 | falling calm, long | both ways | -0.001 | 0.000 | -5.22 | In falling calm, long, the strategies the portfolio holds make +45.61 points the rest of the time and -8.12 points in its 5 deepest falls (lost in 2 of them), carried by 13 held strategies. |
| 6 | H008 | choppy agitated, long | rise without cost | -0.004 | 0.007 | -0.61 | In choppy agitated, long, the strategies the portfolio holds make +30.62 points the rest of the time and -3.84 points in its 5 deepest falls (lost in 2 of them), carried by 13 held strategies. |
| 7 | H001 | rising calm, long | both ways | -0.315 | 0.127 | -2.48 | In rising calm, long, the strategies the portfolio holds make +98.69 points the rest of the time and -22.08 points in its 5 deepest falls (lost in 5 of them), carried by 13 held strategies. |

The commands (`VENV_PYTHON`: the pinned venv):

1. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h004_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H004.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
2. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h005_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H005.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
3. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h006_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H006.theme.txt)" --data-use 2 --target-box "rising agitated, short"`
4. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h007_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H007.theme.txt)" --data-use 2 --target-box "choppy agitated, short"`
5. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h003_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H003.theme.txt)" --data-use 2 --target-box "falling calm, long"`
6. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h008_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H008.theme.txt)" --data-use 2 --target-box "choppy agitated, long"`
7. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev14_20261214_h001_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev14_20261214_run/H001.theme.txt)" --data-use 2 --target-box "rising calm, long"`

## Every hypothesis

| Id | Parent | Position | Box | Status | Statement |
|---|---|---|---|---|---|
| H001 |  | both ways | rising calm, long | research direction | The portfolio lacks a long strategy for calm rising coins that gets out when a quiet uptrend starts to fail; it would earn while those trends last and keep or earn its points in the falls where the held longs in this box lose most. |
| H002 |  | hedge | choppy calm, long | needs information | The portfolio lacks a long strategy that buys calm range-bound coins only after a sudden forced sell-off below their range; it would earn in the short crashes where the held longs in this box lose, and stay out otherwise. |
| H003 |  | both ways | falling calm, long | research direction | The portfolio lacks a long strategy for calm falling coins that enters only once selling is exhausted; it would earn on the reversals the rest of the time and avoid the continuing declines where the held longs in this box lose during the falls. |
| H004 |  | hedge | rising agitated, long | research direction | The portfolio lacks a long strategy for agitated rising coins that waits for a blow-off to cool before buying the pullback; it would earn in the falls that follow a blow-off, where the held longs in this box lose, at little cost the rest of the time. |
| H005 |  | rise without cost | rising agitated, long | research direction | The portfolio lacks a strong-breakout long for agitated rising coins; this box is far rarer inside the portfolio's falls than outside them, so any return such a strategy earns adds to the portfolio without adding to its worst fall. |
| H006 |  | rise without cost | rising agitated, short | research direction | The portfolio lacks a short strategy that sells failed spikes in agitated rising coins; this box almost never occurs during the portfolio's falls, so its earnings would raise the return without deepening the worst fall. |
| H007 |  | rise without cost | choppy agitated, short | research direction | The portfolio lacks a short strategy that fades rallies to the top of the range in agitated range-bound coins; the box is rarer in the falls than outside them, so its return comes at no cost to the worst fall. |
| H008 |  | rise without cost | choppy agitated, long | research direction | The portfolio lacks a long strategy that buys dips to the bottom of the range in agitated range-bound coins; the box is rarer in the falls than outside them, so what it earns raises the return without adding to the worst fall. |
| H009 |  | rise with cost | falling agitated, short | needs information | The portfolio lacks a short strategy that follows agitated declines; it would earn the continuation of violent downtrends the rest of the time and helps if what it earns exceeds what it loses on sharp short-covering rallies during the falls. |
| H010 |  | rise with cost | falling agitated, long | needs information | The portfolio lacks a long strategy that buys capitulation bounces in agitated falling coins; the bounces earn well the rest of the time, and it helps if those earnings exceed what failed bounces cost during the falls. |

## The draw, by box

| Box | Tried | Finds | Chance drawn | Gain drawn (from) | Expected |
|---|---|---|---|---|---|
| falling agitated, long | 84 | 4 | 0.060 | +1.17 (the box's finds) | +0.070 |
| choppy calm, long | 36 | 3 | 0.135 | +0.37 (the box's finds) | +0.050 |
| rising agitated, long | 63 | 1 | 0.007 | +0.39 (the box's finds) | +0.003 |
| rising agitated, short | 26 | 0 | 0.000 | +1.17 (every box's finds) | +0.001 |
| rising calm, short | 43 | 0 | 0.000 | -5.22 (every box's finds) | -0.000 |
| choppy calm, short | 22 | 0 | 0.000 | -3.22 (every box's finds) | -0.000 |
| choppy agitated, short | 20 | 0 | 0.000 | +1.17 (every box's finds) | +0.000 |
| falling calm, short | 45 | 0 | 0.000 | -2.10 (every box's finds) | -0.000 |
| falling agitated, short | 59 | 0 | 0.000 | +0.37 (every box's finds) | +0.000 |
| falling calm, long | 16 | 0 | 0.000 | -5.22 (every box's finds) | -0.001 |
| choppy agitated, long | 38 | 1 | 0.007 | -0.61 (the box's finds) | -0.004 |
| rising calm, long | 67 | 12 | 0.127 | -2.48 (the box's finds) | -0.315 |
