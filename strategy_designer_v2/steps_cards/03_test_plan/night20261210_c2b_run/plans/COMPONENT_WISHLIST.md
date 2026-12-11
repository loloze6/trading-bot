# Component wish list

One block per idea that needs components the catalogue does not have.

## 122-01_young-deep-fall-rebound_1d
- Component: YoungLegDepthInUsualMovesComponent: from closes only, H = the highest of the last `period` closes (bar t included), k = bars since that close, s = std (ddof 1) of the last 30 one-bar returns; output max(0, H − close[t]) / H / s x max(0, `max_bars` − k) / `max_bars`. It is 0 at the high and for legs older than `max_bars`, and grows as the fall deepens in usual moves and as the leg is younger | measures: situation

## 122-02_concentrated-fall-share-rebound_1d
- Component: LegRecentFallShareComponent: from closes only, with `period` (60) and `recent` (3). The leg starts at bar j, the most recent highest close of the last `period` closes. When close[t] < close[j], the output is max(0, close[t-`recent`] − close[t]) / (close[j] − close[t]), clipped to [0, 1]; otherwise it is 0. It is 0 when the last 3 days did not fall and grows toward 1 as more of the leg came in them; it is graded and continuous while the leg lasts. | measures: situation

## 122-03_fall-speed-rebound_1d
- Component: LegFallSpeedInUsualMovesComponent: from closes only, j = the bar of the highest close among close[t-`period`+1 .. t] (the most recent one on a tie, e.g. `period` 90), k = t − j, and s = the std (ddof 1) of the last 30 one-bar returns close[i]/close[i-1] − 1. Output max(0, (close[j] − close[t]) / close[j]) / k / s, and 0 when k = 0. Never negative, 0 at a fresh closing high, and it grows as the leg down is deeper and younger against the usual daily swing | measures: situation
