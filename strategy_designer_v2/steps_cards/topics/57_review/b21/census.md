# B21: the census of the tested ideas (written by `census.py`; read `runs/B21_RUN.md`)

1474 tested ideas (a backtest record and a step 5 verdict), 76 runs. Ideas with a verdict and no config: 35. Verdicts: inconclusive 796, confirmed 572, no effect 51, mismatch 23, not observable 17, rejected 15.
An idea counts once in each notion and each mechanism it holds (the shares can add up to more than 100 %); the combinations are exclusive. Confirmed: step 5 on the idea's own record; paying: confirmed and step 6 "profitable enough" on it; on the common record: confirmed and profitable on the 25 coins, where that record exists.

## By watched notion (counted once in each)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| the close | 1354 | 91.9 % | 524 | 134 | 64 |
| the bar's shape | 309 | 21.0 % | 120 | 34 | 20 |
| the volume | 160 | 10.9 % | 63 | 10 | 4 |
| the calendar | 0 | 0.0 % | 0 | 0 | 0 |
| funding and derivatives | 0 | 0.0 % | 0 | 0 | 0 |
| trades and the order book | 0 | 0.0 % | 0 | 0 | 0 |
| other coins and the market | 0 | 0.0 % | 0 | 0 | 0 |
| outside the market | 0 | 0.0 % | 0 | 0 | 0 |
| none | 1 | 0.1 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## By combination of watched notions (exclusive)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| close | 1028 | 69.7 % | 402 | 104 | 51 |
| close + shape | 235 | 15.9 % | 86 | 25 | 12 |
| volume | 69 | 4.7 % | 27 | 5 | 3 |
| close + volume | 67 | 4.5 % | 23 | 3 | 0 |
| shape | 50 | 3.4 % | 21 | 7 | 7 |
| close + shape + volume | 24 | 1.6 % | 13 | 2 | 1 |
| none | 1 | 0.1 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## By mechanism (counted once in each)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| continuation | 688 | 46.7 % | 246 | 92 | 55 |
| reversal | 597 | 40.5 % | 259 | 38 | 7 |
| breakout | 29 | 2.0 % | 5 | 5 | 1 |
| support and resistance | 12 | 0.8 % | 5 | 0 | 0 |
| volatility | 109 | 7.4 % | 43 | 14 | 10 |
| trend strength | 6 | 0.4 % | 2 | 0 | 0 |
| volume | 86 | 5.8 % | 31 | 6 | 3 |
| divergence | 2 | 0.1 % | 0 | 0 | 0 |
| calendar | 0 | 0.0 % | 0 | 0 | 0 |
| positioning and sentiment | 0 | 0.0 % | 0 | 0 | 0 |
| chosen by a model | 23 | 1.6 % | 7 | 0 | 1 |
| none | 1 | 0.1 % | 0 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## By combination of mechanisms (exclusive; the 15 largest, then the rest)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| continuation | 631 | 42.8 % | 228 | 85 | 52 |
| reversal | 542 | 36.8 % | 242 | 35 | 6 |
| volatility | 88 | 6.0 % | 34 | 10 | 8 |
| volume | 75 | 5.1 % | 27 | 5 | 3 |
| continuation + reversal | 34 | 2.3 % | 10 | 2 | 1 |
| chosen by a model | 22 | 1.5 % | 7 | 0 | 1 |
| breakout | 21 | 1.4 % | 3 | 3 | 1 |
| reversal + volatility | 11 | 0.7 % | 3 | 0 | 0 |
| support and resistance | 11 | 0.7 % | 5 | 0 | 0 |
| continuation + breakout | 8 | 0.5 % | 2 | 2 | 0 |
| continuation + volatility | 7 | 0.5 % | 4 | 3 | 2 |
| the rest | 6 | 0.4 % | 1 | 1 | 0 |
| trend strength | 6 | 0.4 % | 2 | 0 | 0 |
| reversal + volume | 6 | 0.4 % | 2 | 0 | 0 |
| continuation + volume | 4 | 0.3 % | 1 | 0 | 0 |
| continuation + reversal + volatility | 2 | 0.1 % | 1 | 0 | 0 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## By complexity

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| 0. reads nothing (a constant only) | 1 | 0.1 % | 0 | 0 | 0 |
| 1. one reading | 1154 | 78.3 % | 443 | 114 | 63 |
| 2. a combination | 296 | 20.1 % | 122 | 32 | 10 |
| 3. a fitted model | 23 | 1.6 % | 7 | 0 | 1 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## The regime detector's notions (counted apart: where the idea acts, not what it reads)

| | Ideas | Share | Confirmed | Paying | Paying on the common record |
|---|---|---|---|---|---|
| the close | 956 | 64.9 % | 309 | 107 | 45 |
| the bar's shape | 191 | 13.0 % | 57 | 16 | 13 |
| the volume | 69 | 4.7 % | 22 | 8 | 1 |
| the calendar | 158 | 10.7 % | 113 | 10 | 4 |
| funding and derivatives | 0 | 0.0 % | 0 | 0 | 0 |
| trades and the order book | 0 | 0.0 % | 0 | 0 | 0 |
| other coins and the market | 0 | 0.0 % | 0 | 0 | 0 |
| outside the market | 0 | 0.0 % | 0 | 0 | 0 |
| none | 366 | 24.8 % | 167 | 31 | 26 |
| all ideas | 1474 | 100 % | 572 | 146 | 74 |

## By night: the share of ideas reading each notion, and holding each mechanism

| | Ideas | the close | the bar's shape | the volume | the calendar | continuation | reversal | breakout | support and resistance | volatility | trend strength | volume | divergence | calendar | positioning and sentiment | chosen by a model |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| night 3 | 144 | 92 % | 32 % | 0 % | 0 % | 51 % | 19 % | 17 % | 8 % | 11 % | 0 % | 0 % | 0 % | 0 % | 0 % | 7 % |
| night 4 | 136 | 98 % | 9 % | 18 % | 0 % | 49 % | 56 % | 0 % | 0 % | 2 % | 1 % | 1 % | 0 % | 0 % | 0 % | 0 % |
| night 6 | 128 | 87 % | 15 % | 10 % | 0 % | 47 % | 38 % | 0 % | 0 % | 9 % | 0 % | 9 % | 0 % | 0 % | 0 % | 0 % |
| night 7 | 174 | 95 % | 34 % | 2 % | 0 % | 41 % | 45 % | 3 % | 0 % | 10 % | 1 % | 2 % | 0 % | 0 % | 0 % | 0 % |
| night 8 | 177 | 86 % | 21 % | 17 % | 0 % | 55 % | 29 % | 0 % | 0 % | 6 % | 0 % | 14 % | 0 % | 0 % | 0 % | 0 % |
| night 9 | 184 | 93 % | 31 % | 4 % | 0 % | 69 % | 23 % | 0 % | 0 % | 10 % | 0 % | 3 % | 0 % | 0 % | 0 % | 0 % |
| night 10 | 39 | 90 % | 21 % | 23 % | 0 % | 51 % | 28 % | 0 % | 0 % | 3 % | 0 % | 21 % | 0 % | 0 % | 0 % | 0 % |
| night 11 | 38 | 89 % | 8 % | 5 % | 0 % | 45 % | 37 % | 0 % | 0 % | 21 % | 0 % | 5 % | 0 % | 0 % | 0 % | 0 % |
| other runs | 454 | 92 % | 15 % | 16 % | 0 % | 34 % | 54 % | 0 % | 0 % | 5 % | 1 % | 6 % | 0 % | 0 % | 0 % | 3 % |

## What is absent

- Watched notions with no idea: the calendar, funding and derivatives, trades and the order book, other coins and the market, outside the market; under 2%: none.
- Mechanisms with no idea: calendar, positioning and sentiment; under 2%: breakout, support and resistance, trend strength, divergence, chosen by a model.

Components that exist in the bot and that no tested idea's strategy ever used (in a regime detector or not), by notion and reading:

| Component | Notions | Reading | In a regime detector (configs) | Why (`components.csv`) |
|---|---|---|---|---|
| `HourOfDayComponent` | calendar | time | 91 | the coming bar's hour (UTC) |
| `HoursToSettlementComponent` | calendar | time | 15 | hours to the next funding settlement |
| `WeekdayComponent` | calendar | time | 93 | the coming bar's weekday |
| `MeanAbsReturnComponent` | close | agitation | 0 | mean absolute return: the usual move |
| `MeanAbsoluteMoveRankComponent` | close | agitation | 1 | rank of the usual move among its past |
| `VolatilityMedianAgeComponent` | close | agitation | 1 | how long the swing has stayed on its side of its median |
| `VolatilityPercentileRegimeComponent` | close | agitation | 362 | rank of today's swing among its past year: how agitated the coin is |
| `PriorBreakoutCloseCountComponent` | close | break | 0 | how many recent closes broke above their prior high |
| `FailedBreakoutDepthRunUpDiscountComponent` | close | failed_break | 0 | fall back after a breakout, discounted by the run-up |
| `FailedBreakoutDepthVolatilityRatioComponent` | close | failed_break | 0 | fall back after a breakout times a swing ratio |
| `ExcessPowerReversalTimesMaDistanceComponent` | close | learned | 0 | fitted predictive power of a reversal times the distance from the average |
| `SignalPredictivePowerComponent` | close | learned | 0 | how well a signal predicted lately (correlation) |
| `BarsSinceHighComponent` | close | level | 4 | how recent the last new closing high is |
| `EMADiff` | close | move | 0 | the MACD line, fast minus slow average |
| `GatedSmaTrendLongOnlyComponent` | close | move | 0 | on/off: long above the average, entered only when the efficiency ratio is high |
| `MacdHistogramComponent` | close | move | 0 | the MACD histogram as a percent of the close |
| `MacdHistogramCrossoverComponent` | close | move | 0 | on/off: the MACD histogram crosses zero |
| `MacroTrendFilterComponent` | close | move | 0 | percent distance of the close from a long average |
| `PriceOverextensionHedgeComponent` | close | move | 0 | minus the z-score of the close against its average: grows after falls |
| `RiseBeyondLargestMovesComponent` | close | move | 0 | the rise left once its largest one-bar gains are taken out |
| `SmaTrendLongOnlyComponent` | close | move | 0 | on/off: long while the close is above its average |
| `VolatilityRankedFallComponent` | close | move | 0 | today's fall in usual moves times the rank of today's swing |
| `RSquaredRegimeComponent` | close | trend_strength | 0 | R-squared of a straight line through the closes: how straight the path is, no direction |
| `VarianceRatioComponent` | close | trend_strength | 0 | variance ratio: do moves persist (above 1) or come back (below 1), no direction |
| `IchimokuBelowCloudDistancePerWidthComponent` | close + shape | level | 0 | how far the close sits under the cloud |
| `SwingHighProximityComponent` | close + shape | level | 0 | nearness to the next swing high above |
| `ADXDirectionalComponent` | close + shape | move | 0 | +DI against -DI: which side has moved more lately |
| `IchimokuCloudCrossAgeComponent` | close + shape | move | 7 | how long since the cloud lines crossed, signed |
| `KeltnerBreakoutComponent` | close + shape | move | 0 | distance of the close from its average in true-range units |
| `NetMoveRangeAgeComponent` | close + shape | move | 0 | how long the path has been straight, signed |
| `OpenRiseGivebackShareComponent` | close + shape | move | 0 | how much of the intrabar rise was given back |
| `PriorSlideDiscountedScaledFallRangeMultipleComponent` | close + shape | move | 0 | a fall times the range multiple, discounted by an earlier slide |
| `UpperWickComponent` | close + shape | move | 0 | the bar's upper wick: an intrabar rise that was sold |
| `DownBarVolumeFadeComponent` | close + volume | volume | 0 | how volume on down bars has faded |
| `DownUpVolumeSkewComponent` | close + volume | volume | 0 | mean volume on down days against up days |
| `VolumeExpansionHedgeComponent` | close + volume | volume | 0 | on/off: up bars on below-average volume |
| `FundingRateComponent` | funding | positioning | 0 | the latest funding rate, sign flipped: against the side that pays |
| `FundingRateMeanReversionComponent` | funding + calendar | positioning | 0 | on/off at funding settlements: against the side that pays |
| `FearGreedComponent` | outside | positioning | 0 | 50 minus the Fear and Greed index: against the crowd |
| `FearGreedContrarianComponent` | outside + calendar | positioning | 0 | on/off: long in fear, short in greed (Fear and Greed index) |
| `WhaleLargeTradeImbalanceComponent` | trades | positioning | 0 | signed share of large trades' notional held for several bars (a trades feed) |
