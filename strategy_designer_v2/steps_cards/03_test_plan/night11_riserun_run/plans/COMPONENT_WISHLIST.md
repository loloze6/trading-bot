# Component wish list

One block per idea that needs components the catalogue does not have.

## 091-03_one-sided-rise-share-reverses_4h
- Component: UpBarShareOfRiseComponent: over the last `period` (6) one-bar close changes, the number with close[i] > close[i-1] divided by `period`, when close[t] > close[t-`period`], else 0; read from closes only; 0 to 1, growing by 1/`period` with each further up bar in the rising window, and 1 when every bar of the rise closed up | measures: situation
