# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01.e2.e1.e1_young-calm-uptrend-continues_1d
- Component: RisingCalmYouthComponent: reads closes only, with the regime's own settings: SMA `period` 200, `vol_period` 90, `lookback_period` 365, the 20-bar hold, and `min_age` 14. n_trend = consecutive bars with close above SMA(200). n_calm = consecutive bars with the 90-day swing at or under its past-365-day median, as in `VolatilityMedianAgeComponent`. age = min(n_trend, n_calm) − 20, the days since entering rising calm. Output: 0 when age < `min_age`; otherwise 1 / (1 + max(0, age − `min_age`) / `min_age`). It is graded and never negative. It is largest early in the second to fifth week and shrinks smoothly as the calm uptrend ages. | measures: situation
