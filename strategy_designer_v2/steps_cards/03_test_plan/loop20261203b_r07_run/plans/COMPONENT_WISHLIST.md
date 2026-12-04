# Component wish list

One block per idea that needs components the catalogue does not have.

## 106-01.b2.d3_recent-deep-fall-holding_1d
- Component: LargestFallInWindowComponent: max over i = t-9 .. t of max(0, -(close[i]/close[i-1] - 1)) x 100, from closes only, `period` 10; 0 when no bar of the window closed down, growing linearly with the window's deepest daily fall (a `side` "down" setting of LargestScaledRiseInWindowComponent, unscaled, would do) | measures: situation
