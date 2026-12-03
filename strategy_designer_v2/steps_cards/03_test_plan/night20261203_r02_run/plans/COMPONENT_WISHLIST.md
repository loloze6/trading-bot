# Component wish list

One block per idea that needs components the catalogue does not have.

## 096-03_range-top-rejection-decline_1d
- Component: PriorHighProbeComponent: (high[t] − max(high[t-`period`] .. high[t-1])) / max(high[t-`period`] .. high[t-1]) x 100, from the high column with bar t excluded from the level. It is signed: 0 when the day's high exactly reaches the prior 30-day high, positive and growing as the intraday push goes further above it, negative below it. A regime rule `gte` 0 selects the situation. A second rule, on `DistanceFromHighComponent` (`source` "high", `exclude_current` 1, `period` 30) `lt` 0, keeps only days whose close fell back below the level. | measures: situation
