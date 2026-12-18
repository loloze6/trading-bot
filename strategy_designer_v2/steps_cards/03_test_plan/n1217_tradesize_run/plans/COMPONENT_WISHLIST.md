# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01.c1_crowd-selloff-rebounds-two-days_1d
- Component: TradeCountRatio: trade_count[t] divided by the mean of trade_count over the last 30 bars, as a ratio or its log, from the `trade_count` feed. It is 1 (log 0) at the norm and grows as the day's number of trades jumps above it. | measures: situation

## 133-01.c2_choppy-crowd-selloff-rebounds_1d
- Component: TradeCountRatioComponent: ln(sum of `trade_count` over the last `period` bars, bar t included, divided by `period`, over the mean of `trade_count` across the last `base_period` bars, bar t included), with `period` 1 and `base_period` 30; above 0 and growing as today's trades exceed their 30-day norm, below 0 when they fall short | measures: situation

## 133-01.c3_crowd-rally-continues-next-day_1d
- Component: TradeCountRatioComponent: ln(trade_count[t] / mean(trade_count[t-29 .. t])), from the `trade_count` feed (bar t included, the same base as `AverageTradeSizeComponent` with `base_period` 30); 0 at the norm, it grows as the day's number of trades jumps above its 30-day norm | measures: situation

## 133-02.g1_small-trade-moves-keep-going_1d
- Component: ShrinkWeightedMoveComponent: (close[t] / close[t-3] − 1) x max(0, 1 − size(3) / size(30)), where size(n) = sum of `volume` / sum of `trade_count` over the last n rows (bar t included), from the close, volume and the `trade_count` feed. It is signed like the three-day move, is 0 when trade size is at or above its norm, and grows with both the move and the shrink. | measures: comparison

## 133-02.g2.g2.g1_trade-count-burst-move-continues_1d
- Component: TradeCountWindowRatio: sum of `trade_count` over bars t-2..t divided by (3 x the mean of `trade_count` over the 30 bars before them, t-32..t-3), minus 1; read from the `trade_count` feed; 0 at the usual count, and it grows as the three-day count rises above its norm | measures: situation
- Component: TradeCountJumpSignedMove: (close[t]/close[t-3] - 1) divided by the mean absolute three-day return over the last 30 bars, times max(0, TradeCountWindowRatio); read from closes and `trade_count`; signed like the three-day move, 0 when the count is not above its norm, and its size grows with both the move and the jump | measures: comparison

## 133-02.g2.g2.g2_crowd-rise-keeps-rising_1d
- Component: ThreeDayTradeCountRatio: sum of trade_count over bars t-2..t divided by 3 x mean(trade_count over the 30 bars before them), minus 1 (a `short_period` setting on `TradeCountRatioComponent`). It reads the `trade_count` feed only, is 0 at the norm, and grows continuously as the three-day count rises above it | measures: situation
