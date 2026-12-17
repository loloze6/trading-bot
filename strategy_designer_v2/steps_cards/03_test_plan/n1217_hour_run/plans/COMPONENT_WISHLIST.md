# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03_thinner-hours-larger-reversal_1h
- Component: HabitualQuietHoursReversal: -(close[t]/close[t-4] - 1) / m x (mean over the last D days of the 24-bar mean volume) / (mean over the last D days of the volume at the same four clock hours, bars t-24k-3 .. t-24k, k = 1..D). Here m is the mean absolute 4-bar return over a window, and D is for example 30 days. It reads close and volume. The value is signed against the move and grows with the move's size in usual moves and as those hours are habitually quieter than the day. | measures: situation
