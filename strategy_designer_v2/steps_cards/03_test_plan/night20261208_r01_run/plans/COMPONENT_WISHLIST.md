# Component wish list

One block per idea that needs components the catalogue does not have.

## 114-02_young-fall-bounce-given-back_1d
- Component: RiseTimesFallingStateYouth: from closes, max(0, close[t]/close[t-5] − 1) × 100 × 1/(1 + a), where a is the number of bars since the close's run below its 200-bar SMA first reached 20 bars in a row (a = n − 20 for a run of n ≥ 20 bars), and 0 when the close has not been below its SMA for 20 bars; it grows with the size of the 5-day rise and shrinks smoothly as the falling state ages | measures: situation

## 114-03.g2.b2_young-decline-bounce-five-days_1d
- Component: YoungFallWeightedReturn: from closes, the 10-bar return (close[t] / close[t-10] - 1, percent) times 1 / (1 + a), where a = max(0, n - 20) and n = consecutive closes below their 200-bar SMA ending at bar t (a = 0 the day the falling state is confirmed). It is signed like the 10-bar return and grows with the rise. It shrinks smoothly toward 0 as the falling state ages. | measures: comparison
