# Component wish list

One block per idea that needs components the catalogue does not have.

## 114-03.g2.b2_young-decline-bounce-five-days_1d
- Component: YoungFallWeightedReturn: from closes, the 10-bar return (close[t] / close[t-10] - 1, percent) times 1 / (1 + a), where a = max(0, n - 20) and n = consecutive closes below their 200-bar SMA ending at bar t (a = 0 the day the falling state is confirmed). It is signed like the 10-bar return and grows with the rise. It shrinks smoothly toward 0 as the falling state ages. | measures: comparison
