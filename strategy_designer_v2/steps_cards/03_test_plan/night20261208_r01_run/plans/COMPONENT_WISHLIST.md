# Component wish list

One block per idea that needs components the catalogue does not have.

## 114-02_young-fall-bounce-given-back_1d
- Component: RiseTimesFallingStateYouth: from closes, max(0, close[t]/close[t-5] − 1) × 100 × 1/(1 + a), where a is the number of bars since the close's run below its 200-bar SMA first reached 20 bars in a row (a = n − 20 for a run of n ≥ 20 bars), and 0 when the close has not been below its SMA for 20 bars; it grows with the size of the 5-day rise and shrinks smoothly as the falling state ages | measures: situation
