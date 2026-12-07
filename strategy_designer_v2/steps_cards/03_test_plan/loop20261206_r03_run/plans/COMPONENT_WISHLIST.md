# Component wish list

One block per idea that needs components the catalogue does not have.

## 103-02.d2.b1_wide-day-near-high-more-coins_1d
- Component: RangeInUsualMovesNearHighComponent: (high[t] − low[t]) / close[t] / s20 x 1 / (1 + D). s20 is the std (ddof 1) of the last 20 one-bar close returns, bar t's included. D = (max(close[t-19..t]) − close[t]) / max(close[t-19..t]) x 100. It reads high, low and close; it is never negative and grows with the day's range in usual moves and as the close nears its 20-day closing high. | measures: situation
