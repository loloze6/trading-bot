# Research directions, campaign casev24_20261214

Portfolio: `strategy_designer_v2/steps_cards/runs/reasoning_layer_v2_test/portfolios/v24_24coins.json`. Written 2026-12-14T01:10:00Z. Stopped: no rejected hypothesis left to answer. Model calls: 0.4968 USD. Seed of the draw: 20261214.

## The research directions, ranked (expected gain drawn: chance x what a find adds, in points)

| Rank | Hypothesis | Box | Position | Expected gain (draw) | Chance | Gain drawn | Bar |
|---|---|---|---|---|---|---|---|
| 1 | H003 | choppy calm, long | both ways | +0.022 | 0.135 | +0.16 | In choppy calm, long, the strategies the portfolio holds make +66.02 points the rest of the time and -17.41 points in its 5 deepest falls (lost in 3 of them), carried by 14 held strategies. |
| 2 | H006 | rising agitated, long | rise without cost | +0.001 | 0.007 | +0.11 | In rising agitated, long, the strategies the portfolio holds make +79.34 points the rest of the time and -3.54 points in its 5 deepest falls (lost in 2 of them), carried by 12 held strategies. |
| 3 | H008 | choppy agitated, short | rise without cost | +0.000 | 0.000 | +0.65 | In choppy agitated, short, the strategies the portfolio holds make +0.51 points the rest of the time and +0.62 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 4 | H009 | falling agitated, short | rise with cost | +0.000 | 0.000 | +0.16 | In falling agitated, short, the strategies the portfolio holds make -0.20 points the rest of the time and +0.14 points in its 5 deepest falls (lost in 0 of them), carried by 5 held strategies. |
| 5 | H010 | choppy calm, short | rise with cost | -0.000 | 0.000 | -2.50 | In choppy calm, short, the strategies the portfolio holds make +4.32 points the rest of the time and +0.81 points in its 5 deepest falls (lost in 1 of them), carried by 6 held strategies. |
| 6 | H004 | falling calm, long | both ways | -0.001 | 0.000 | -3.88 | In falling calm, long, the strategies the portfolio holds make +42.44 points the rest of the time and -7.39 points in its 5 deepest falls (lost in 2 of them), carried by 14 held strategies. |
| 7 | H001 | rising calm, long | both ways | -0.286 | 0.127 | -2.25 | In rising calm, long, the strategies the portfolio holds make +91.85 points the rest of the time and -20.85 points in its 5 deepest falls (lost in 5 of them), carried by 14 held strategies. |
| 8 | H002 | rising calm, long | rise with cost | -0.286 | 0.127 | -2.25 | In rising calm, long, the strategies the portfolio holds make +91.85 points the rest of the time and -20.85 points in its 5 deepest falls (lost in 5 of them), carried by 14 held strategies. |

The commands (`VENV_PYTHON`: the pinned venv):

1. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h003_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H003.theme.txt)" --data-use 2 --target-box "choppy calm, long"`
2. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h006_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H006.theme.txt)" --data-use 2 --target-box "rising agitated, long"`
3. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h008_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H008.theme.txt)" --data-use 2 --target-box "choppy agitated, short"`
4. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h009_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H009.theme.txt)" --data-use 2 --target-box "falling agitated, short"`
5. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h010_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H010.theme.txt)" --data-use 2 --target-box "choppy calm, short"`
6. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h004_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H004.theme.txt)" --data-use 2 --target-box "falling calm, long"`
7. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h001_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H001.theme.txt)" --data-use 2 --target-box "rising calm, long"`
8. `python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run casev24_20261214_h002_run --python VENV_PYTHON --theme "$(cat strategy_designer_v2/steps_cards/reasoning/directions/casev24_20261214_run/H002.theme.txt)" --data-use 2 --target-box "rising calm, long"`

## Every hypothesis

| Id | Parent | Position | Box | Status | Statement |
|---|---|---|---|---|---|
| H001 |  | both ways | rising calm, long | research direction | A long strategy for calm uptrends that rides the steady drift but steps aside at the first sign the advance is breaking would raise the return at the accepted fall. It would earn where the portfolio earns most the rest of the time, and it would earn instead of lose in the box that costs the portfolio the most points in all five of its deepest falls. |
| H002 |  | rise with cost | rising calm, long | research direction | A second, differently conditioned long strategy for calm uptrends, built to capture more of the drift the portfolio leaves against holding, would raise the return at the accepted fall if what it earns the rest of the time is larger than what it adds to the falls. |
| H003 |  | both ways | choppy calm, long | research direction | A long strategy for calm sideways markets that buys only at confirmed range lows, with exits that fire when the range gives way, would raise the return at the accepted fall. It would add to the range gains of the rest of the time and earn, rather than lose, in a box that costs the portfolio heavily in its falls. |
| H004 |  | both ways | falling calm, long | research direction | A long strategy for calm downtrends that buys exhaustion of selling, not continuation, would raise the return at the accepted fall by earning in a box where the portfolio's longs lose during its falls, while still earning the rest of the time. |
| H005 |  | hedge | choppy agitated, long | needs information | A rarely active long strategy that buys sharp washouts in agitated sideways markets would raise the return at the accepted fall. The loss it cuts in the falls in this box would outweigh the little it earns or costs the rest of the time. |
| H006 |  | rise without cost | rising agitated, long | research direction | A long strategy for agitated uptrends that captures more of the strong, fast advances would raise the return at the accepted fall. The box is almost absent from the portfolio's falls, so any return it earns adds to the return without adding to the falls. |
| H007 |  | rise without cost | rising agitated, short | needs information | A short strategy that sells blow-off exhaustion in agitated uptrends would raise the return at the accepted fall. The box is almost absent from the portfolio's falls, and the portfolio's present shorts there lose the rest of the time. |
| H008 |  | rise without cost | choppy agitated, short | research direction | A short strategy that sells failed rallies inside agitated sideways markets would raise the return at the accepted fall. The box is rarer in the portfolio's falls than the rest of the time, so what it earns adds return at little cost to the falls. |
| H009 |  | rise with cost | falling agitated, short | research direction | A short strategy that follows the continuation of agitated declines would raise the return at the accepted fall if what it earns the rest of the time exceeds what it may lose on violent rebounds during the portfolio's falls. The portfolio's present shorts there earn about nothing while the coins fall. |
| H010 |  | rise with cost | choppy calm, short | research direction | A short strategy that fades the tops of calm ranges would raise the return at the accepted fall if what it earns the rest of the time exceeds any loss it adds during the portfolio's falls. Holding the coins on those days loses while the portfolio's shorts there earn little. |

## The draw, by box

| Box | Tried | Finds | Chance drawn | Gain drawn (from) | Expected |
|---|---|---|---|---|---|
| falling agitated, long | 84 | 4 | 0.060 | +0.65 (the box's finds) | +0.039 |
| choppy calm, long | 36 | 3 | 0.135 | +0.16 (the box's finds) | +0.022 |
| rising agitated, long | 63 | 1 | 0.007 | +0.11 (the box's finds) | +0.001 |
| rising agitated, short | 26 | 0 | 0.000 | +0.65 (every box's finds) | +0.000 |
| rising calm, short | 43 | 0 | 0.000 | -3.88 (every box's finds) | -0.000 |
| choppy calm, short | 22 | 0 | 0.000 | -2.50 (every box's finds) | -0.000 |
| choppy agitated, short | 20 | 0 | 0.000 | +0.65 (every box's finds) | +0.000 |
| falling calm, short | 45 | 0 | 0.000 | -2.16 (every box's finds) | -0.000 |
| falling agitated, short | 59 | 0 | 0.000 | +0.16 (every box's finds) | +0.000 |
| falling calm, long | 16 | 0 | 0.000 | -3.88 (every box's finds) | -0.001 |
| choppy agitated, long | 38 | 1 | 0.007 | -0.61 (the box's finds) | -0.004 |
| rising calm, long | 67 | 12 | 0.127 | -2.25 (the box's finds) | -0.286 |
