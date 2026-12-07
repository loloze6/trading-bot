# Component wish list

One block per idea that needs components the catalogue does not have.

## 110-01_fast-recovery-speed-rise_1d
- Component: RecoverySpeedAfterSharpFall: on daily bars, find the most recent bar i in the last N bars with a one-bar return of at most -k standard deviations (std of the prior `vol_period` one-bar returns from closes). When close[t] >= close[i-1], with d = t - i bars from the fall to bar t, output the fall's depth in usual moves divided by d. The output is 0 when no such fall exists or the close is still below close[i-1]. It is computed from closes only, and grows continuously as the recovery takes fewer days and as the regained fall is deeper. | measures: comparison
