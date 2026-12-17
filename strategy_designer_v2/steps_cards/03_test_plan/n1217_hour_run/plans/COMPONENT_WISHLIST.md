# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-02_quiet-hour-fall-rebounds_1h
- Component: HabitualHourVolumeShare: for bar t's hour of day, the mean volume at that hour over the last N days (bars t-24k, k = 1..N) divided by the mean volume of all bars over those N days, from the volume column; below 1 for habitually quiet hours, lower the quieter, so a regime rule `lt` a level selects the coin's quiet hours | measures: situation
- Component: QuietStretchFallInUsualMoves: the fall over the current run of consecutive habitually quiet hours ending at bar t, in usual one-bar moves (max(0, -(close[t] / close[start of run - 1] - 1)) / std of recent one-bar returns), 0 outside such a run; from the close and volume columns; grows with the depth of the quiet-hour fall | measures: situation

## 133-03_thinner-hours-larger-reversal_1h
- Component: HabitualQuietHoursReversal: -(close[t]/close[t-4] - 1) / m x (mean over the last D days of the 24-bar mean volume) / (mean over the last D days of the volume at the same four clock hours, bars t-24k-3 .. t-24k, k = 1..D). Here m is the mean absolute 4-bar return over a window, and D is for example 30 days. It reads close and volume. The value is signed against the move and grows with the move's size in usual moves and as those hours are habitually quieter than the day. | measures: situation
