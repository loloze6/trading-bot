# Themes and commands, campaign v21

## rising calm, long

In rising calm markets, the portfolio stays long when the whole market falls: in rising calm, its side lost 95 points on the days the market fell (2016-2021), and it held 0.036 of exposure before those falls against 0.043 before the market's rises: its strategies barely see the falls coming. The research looks for a long strategy that steps aside before the market's falls (long before its rises, out before its falls), in rising calm markets: its exposure clearly lower before the market's falls than before its rises. Its signal must tell the market's coming falls apart from its coming rises, reading information other than what the portfolio's strategies already read through their components (CloseLocationInRangeComponent, MeanAbsScaledFallTimesRiseComponent, MeanBarRangeRatioComponent, PriceEvolutionComponent, PriorDownRunLossOnUpCloseComponent, PriorDownRunOnUpCloseComponent, RSIPullbackComponent, RangeInReturnStdComponent, RecentToPriorVolatilityWeightedReturnComponent, RecentToPriorVolumeScaledReturnComponent, VolatilityScaledReturnComponent). It leaves when its information changes, not after a fixed holding period. What it reads and its exact signal are for the research to find. This is proven wrong if, in rising calm markets, no information read before the close tells the market's next-day falls from its rises.

```
python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v21_risingcalmlong_run --theme "$(cat strategy_designer_v2/steps_cards/reasoning/theme/v21_run/rising-calm-long.theme.txt)" --target-box "rising calm, long" --data-use 2 --budget 30 --python VENV_PYTHON
```

## rising calm, short

In rising calm markets, the portfolio stays long when the whole market falls: in rising calm, its side lost 95 points on the days the market fell (2016-2021), and it held 0.036 of exposure before those falls against 0.043 before the market's rises: its strategies barely see the falls coming. The research looks for a short strategy that leans in before the market's falls (short before its falls, out before its rises), in rising calm markets: its exposure clearly lower before the market's falls than before its rises. Its signal must tell the market's coming falls apart from its coming rises, reading information other than what the portfolio's strategies already read through their components (CloseLocationInRangeComponent, MeanAbsScaledFallTimesRiseComponent, MeanBarRangeRatioComponent, PriceEvolutionComponent, PriorDownRunLossOnUpCloseComponent, PriorDownRunOnUpCloseComponent, RSIPullbackComponent, RangeInReturnStdComponent, RecentToPriorVolatilityWeightedReturnComponent, RecentToPriorVolumeScaledReturnComponent, VolatilityScaledReturnComponent). It leaves when its information changes, not after a fixed holding period. What it reads and its exact signal are for the research to find. This is proven wrong if, in rising calm markets, no information read before the close tells the market's next-day falls from its rises.

```
python3 strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py --run v21_risingcalmshort_run --theme "$(cat strategy_designer_v2/steps_cards/reasoning/theme/v21_run/rising-calm-short.theme.txt)" --target-box "rising calm, short" --data-use 2 --budget 30 --python VENV_PYTHON
```
