# Component wish list

One block per idea that needs components the catalogue does not have.

## 123-01_lower-highs-run-weekly-fall_1d
- Component: LowerHighStreakLength: the number of consecutive bars ending at t (bar t included) with high[i] < high[i-1], capped at `max_bars`, and 0 when bar t's high is not below the prior high; read from the `high` column; it grows by one for each further lower high in the run. | measures: situation
