# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-02_sustained-large-trades-extend-move_1d
- Component: SignedLargeTradeRunStrength: sign(close[t] / close[t-3] − 1) times the sum, over the current run of consecutive bars ending at t where volume/trade_count is above its 30-bar mean (from the `volume` column and the `trade_count` feed), of (that bar's ratio − 1); 0 when the run is shorter than 3 bars; its size grows with each further bar in the run and with how far each bar's average trade size sits above its norm | measures: comparison

## 133-03_small-trade-burst-move-reverts_1d
- Component: TradeCountRatioComponent: trade_count[t] / mean(trade_count[t-30 .. t-1]) − 1, from the trade_count feed, bar t left out of its base; 0 at the norm, and it grows as today's trade count jumps above its 30-day mean | measures: situation
- Component: CrowdBurstReversalComponent: −(close[t] / close[t-1] − 1) / s × max(0, count ratio − 1) × max(0, −size ratio), where s is the std of the last 30 one-bar returns, count ratio is today's trade_count over its prior 30-day mean, and size ratio is (volume/trade_count today) / (volume/trade_count over 30 days) − 1, from close, volume and trade_count. It is signed against the day's move, 0 unless the count is above its norm and the size below it, and it grows with the move, the count jump and the size drop | measures: comparison

## 133-01.c1_crowd-selloff-rebounds-two-days_1d
- Component: TradeCountRatio: trade_count[t] divided by the mean of trade_count over the last 30 bars, as a ratio or its log, from the `trade_count` feed. It is 1 (log 0) at the norm and grows as the day's number of trades jumps above it. | measures: situation

## 133-01.c2_choppy-crowd-selloff-rebounds_1d
- Component: TradeCountRatioComponent: ln(sum of `trade_count` over the last `period` bars, bar t included, divided by `period`, over the mean of `trade_count` across the last `base_period` bars, bar t included), with `period` 1 and `base_period` 30; above 0 and growing as today's trades exceed their 30-day norm, below 0 when they fall short | measures: situation

## 133-01.c3_crowd-rally-continues-next-day_1d
- Component: TradeCountRatioComponent: ln(trade_count[t] / mean(trade_count[t-29 .. t])), from the `trade_count` feed (bar t included, the same base as `AverageTradeSizeComponent` with `base_period` 30); 0 at the norm, it grows as the day's number of trades jumps above its 30-day norm | measures: situation
