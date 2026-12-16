# Component wish list

One block per idea that needs components the catalogue does not have.

## 130-02_aged-calm-uptrend-gives-back_1d
- Component: AboveAverageCalmAgeComponent: min(n_trend, n_calm) when close[t] > SMA(`period` 200)[t] and the 90-day swing is under its past-year median on bar t, else 0. n_trend is the number of consecutive bars, ending at t, whose close is above the 200-bar SMA. n_calm is the number of consecutive bars, ending at t, whose `vol_period` 90 std of one-bar returns has a share of the last 365 values at or under it of 0.5 or less, read as in `VolatilityMedianAgeComponent`. Both are capped at `max_bars` (365). Reads closes only. Its value grows by one for each further bar the coin stays in the rising calm state. | measures: comparison
