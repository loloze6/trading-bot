# Component wish list

One block per idea that needs components the catalogue does not have.

## 096-03_close-near-holders-cost_1d
- Component: VwapBelowProximityComponent: from close and volume over the last `period` bars (200, bar t included), VWAP = sum(close x volume) / sum(volume); D = (VWAP − close[t]) / VWAP x 100; the output is 1 / (1 + D) when close[t] < VWAP and 0 at or above it. It is above 0 and rises toward 1 as a close below the VWAP nears it from below | measures: situation
