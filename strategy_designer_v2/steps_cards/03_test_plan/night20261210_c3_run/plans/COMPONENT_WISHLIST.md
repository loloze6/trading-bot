# Component wish list

One block per idea that needs components the catalogue does not have.

## 122-01_floor-break-after-long-quiet_1d
- Component: QuietSinceLowBreakAgeComponent: on bar t, n = the number of bars since the most recent bar i, before the current run of breaks, with close[i] < min(low[i-`period` .. i-1]) (`period` 20), capped at `max_bars` (for example 120); reads close and low only; grows by one for each further bar the floor held, so a longer quiet rise gives a larger value | measures: situation

## 122-03_floor-break-after-many-tests_1d
- Component: FloorTouchCountComponent: on bar t, L = min(low[t-`period`] .. low[t-1]) (bar t excluded); the output is the number of bars i in t-`period` .. t-1 with (low[i] − L) / L x 100 <= `band` and close[i] > L, read from low and close (defaults `period` 20, `band` 1.0). Optionally it is multiplied by a gate G = 1 when close[t] < L. It is 0 and up, grows by one with each further day that tested and held the floor, and is continuous in the count as touches enter or leave the window | measures: comparison
