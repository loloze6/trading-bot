# Component wish list

One block per idea that needs components the catalogue does not have.

## 114-01_smooth-rise-keeps-rising_1d
- Component: smooth-rise return: (close[t] / close[t-28] − 1) x ER, where ER = abs(close[t] − close[t-28]) / sum of abs(close[j] − close[j-1]) for j = t-27 .. t, from the closes. It is signed like the 28-day return and its size grows with the rise and with its smoothness (0 for a flat move, the full return for a straight-line path). | measures: situation

## 114-02_smooth-slide-keeps-falling_1d
- Component: EfficiencyWeightedReturn: (close[t] / close[t-28] - 1) x 100 x ER, where ER = abs(close[t] - close[t-28]) / sum of abs(close[j] - close[j-1]) for j = t-27 .. t, from closes; signed like the 28-day return, it grows with the size of the net move and with how large a share of the path's total movement that net move is (a larger smooth fall reads more negative) | measures: comparison
