# Component wish list

One block per idea that needs components the catalogue does not have.

## 123-01_lower-highs-run-weekly-fall_1d
- Component: LowerHighStreakLength: the number of consecutive bars ending at t (bar t included) with high[i] < high[i-1], capped at `max_bars`, and 0 when bar t's high is not below the prior high; read from the `high` column; it grows by one for each further lower high in the run. | measures: situation

## 123-02_lower-highs-count-weekly-fall_1d
- Component: LowerHighCountComponent: the number of bars i in t-`window`+1 .. t (`window` 10) with high[i] < high[i-1], read from the high column; it runs 0 to `window`, rising by one for each further lower high in the window | measures: situation

## 123-03_lower-highs-delayed-fall_1d
- Component: LowerHighStreakLengthComponent: n = the number of consecutive bars i ending at t-`lag` with high[i] < high[i-1], capped at `max_bars` (params `max_bars` 30, `lag` 0 or 1). It reads the `high` column only, is 0 when bar t-`lag` did not make a lower high, and grows by one for each further lower high in the run. | measures: situation
