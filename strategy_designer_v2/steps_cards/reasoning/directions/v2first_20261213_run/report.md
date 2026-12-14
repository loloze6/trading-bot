# Research directions, campaign v2first_20261213

Portfolio: `trading-bot/portfolios/v8_24coins/portfolio.json`. Written 2026-12-14T00:47:27Z. Stopped: no rejected hypothesis left to answer. Model calls: 0.1836 USD. Seed of the draw: 1912916039.

## The research directions, ranked (expected gain drawn: chance x what a find adds, in points)

| Rank | Hypothesis | Box | Position | Expected gain (draw) | Chance | Gain drawn | Bar |
|---|---|---|---|---|---|---|---|
| 1 | H002 | choppy calm, long | hedge | +0.014 | 0.025 | +0.56 | In choppy calm, long, the strategies the portfolio holds make +65.56 points the rest of the time and -17.57 points in its 5 deepest falls (lost in 3 of them), carried by 12 held strategies. |
| 2 | H004 | rising agitated, long | rise without cost | +0.005 | 0.016 | +0.30 | In rising agitated, long, the strategies the portfolio holds make +88.57 points the rest of the time and -4.16 points in its 5 deepest falls (lost in 2 of them), carried by 11 held strategies. |
| 3 | H010 | rising agitated, long | both ways | +0.005 | 0.016 | +0.30 | In rising agitated, long, the strategies the portfolio holds make +88.57 points the rest of the time and -4.16 points in its 5 deepest falls (lost in 2 of them), carried by 11 held strategies. |
| 4 | H003 | falling calm, long | both ways | -0.000 | 0.000 | -2.53 | In falling calm, long, the strategies the portfolio holds make +46.59 points the rest of the time and -8.27 points in its 5 deepest falls (lost in 2 of them), carried by 12 held strategies. |
| 5 | H005 | rising agitated, short | rise without cost | -0.000 | 0.000 | -2.53 | In rising agitated, short, the strategies the portfolio holds make -3.51 points the rest of the time and +0.04 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 6 | H009 | falling agitated, short | rise with cost | -0.000 | 0.000 | -0.27 | In falling agitated, short, the strategies the portfolio holds make -0.16 points the rest of the time and +0.16 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 7 | H006 | choppy agitated, short | rise without cost | -0.005 | 0.001 | -8.13 | In choppy agitated, short, the strategies the portfolio holds make +0.49 points the rest of the time and +0.66 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 8 | H007 | choppy agitated, long | rise without cost | -0.008 | 0.016 | -0.47 | In choppy agitated, long, the strategies the portfolio holds make +31.58 points the rest of the time and -4.00 points in its 5 deepest falls (lost in 2 of them), carried by 12 held strategies. |
| 9 | H008 | falling agitated, long | rise with cost | -0.018 | 0.067 | -0.27 | In falling agitated, long, the strategies the portfolio holds make +16.23 points the rest of the time and -0.43 points in its 5 deepest falls (lost in 1 of them), carried by 11 held strategies. |
| 10 | H001 | rising calm, long | both ways | -0.438 | 0.188 | -2.33 | In rising calm, long, the strategies the portfolio holds make +100.55 points the rest of the time and -22.63 points in its 5 deepest falls (lost in 5 of them), carried by 12 held strategies. |

The commands (`VENV_PYTHON`: the pinned venv):

1. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h002_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H002.theme.txt)" --data-use 2 --target-box "choppy calm, long"`
2. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h004_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H004.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
3. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h010_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H010.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
4. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h003_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H003.theme.txt)" --data-use 2 --target-box "falling calm, long"`
5. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h005_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H005.theme.txt)" --data-use 2 --target-box "rising agitated, short"`
6. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h009_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H009.theme.txt)" --data-use 2 --target-box "falling agitated, short"`
7. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h006_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H006.theme.txt)" --data-use 2 --target-box "choppy agitated, short"`
8. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h007_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H007.theme.txt)" --data-use 2 --target-box "choppy agitated, long"`
9. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h008_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H008.theme.txt)" --data-use 2 --target-box "falling agitated, long"`
10. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v2first_20261213_h001_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/v2first_20261213_run/H001.theme.txt)" --data-use 2 --target-box "rising calm, long"`

## Every hypothesis

| Id | Parent | Position | Box | Status | Statement |
|---|---|---|---|---|---|
| H001 |  | both ways | rising calm, long | research direction | A long strategy for calm rising coins that buys only rises backed by broad participation and steps aside before quiet exhaustion would earn in the portfolio's falls, where its present longs lose most, and the rest of the time, raising return on both terms of the rule. |
| H002 |  | hedge | choppy calm, long | research direction | A long strategy that buys sharp washouts to the bottom of a calm range and holds only for the snap-back would earn on the days the portfolio's longs in choppy calm coins are being hit, cutting the second largest source of its falls at little cost the rest of the time. |
| H003 |  | both ways | falling calm, long | research direction | A short-horizon long strategy for calm falling coins that buys only exhausted declines would earn both inside the portfolio's falls, where its present longs there lose, and the rest of the time. |
| H004 |  | rise without cost | rising agitated, long | research direction | A long breakout strategy for agitated rising coins would add return in a box that is rare inside the portfolio's falls, so it would raise return without adding to the falls that set the size. |
| H005 |  | rise without cost | rising agitated, short | research direction | A short strategy that fades blow-off spikes in agitated rising coins would earn where the portfolio's held shorts lose, in a box almost absent from its falls, so it would add return without adding to the falls. |
| H006 |  | rise without cost | choppy agitated, short | research direction | A short strategy that sells sharp spikes to the top of agitated ranges would add return in a box that is rarer inside the portfolio's falls than outside them. |
| H007 |  | rise without cost | choppy agitated, long | research direction | A long strategy that buys sharp dips to the bottom of agitated ranges would add return in a box that is rarer inside the portfolio's falls than the rest of the time. |
| H008 |  | rise with cost | falling agitated, long | research direction | A long strategy that buys capitulation reversals in agitated falling coins would add return the rest of the time, and helps if what it earns outweighs the small losses it may add during the portfolio's falls. |
| H009 |  | rise with cost | falling agitated, short | research direction | A short strategy that follows agitated declines once a rebound fails would earn where the portfolio's held shorts are about flat, and helps if its earnings outweigh what squeezes cost it during the portfolio's falls. |
| H010 |  | both ways | rising agitated, long | research direction | A long strategy for agitated rising coins that cuts its position when volume and moves turn climactic would earn during the portfolio's falls, where its present longs there lose, and would earn the rest of the time. |

## The draw, by box

| Box | Tried | Finds | Chance drawn | Gain drawn (from) | Expected |
|---|---|---|---|---|---|
| choppy calm, long | 36 | 3 | 0.025 | +0.56 (the box's finds) | +0.014 |
| rising agitated, long | 63 | 1 | 0.016 | +0.30 (the box's finds) | +0.005 |
| rising calm, short | 43 | 0 | 0.000 | -0.35 (every box's finds) | -0.000 |
| rising agitated, short | 26 | 0 | 0.000 | -2.53 (every box's finds) | -0.000 |
| choppy calm, short | 22 | 0 | 0.000 | -3.52 (every box's finds) | -0.000 |
| falling calm, long | 16 | 0 | 0.000 | -2.53 (every box's finds) | -0.000 |
| falling calm, short | 45 | 0 | 0.000 | -2.33 (every box's finds) | -0.000 |
| falling agitated, short | 59 | 0 | 0.000 | -0.27 (every box's finds) | -0.000 |
| choppy agitated, short | 20 | 0 | 0.001 | -8.13 (every box's finds) | -0.005 |
| choppy agitated, long | 38 | 1 | 0.016 | -0.47 (the box's finds) | -0.008 |
| falling agitated, long | 84 | 4 | 0.067 | -0.27 (the box's finds) | -0.018 |
| rising calm, long | 67 | 12 | 0.188 | -2.33 (the box's finds) | -0.438 |
