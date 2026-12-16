# Component wish list

One block per idea that needs components the catalogue does not have.

## 101-02.g1.b1.g1_percent-slip-with-swings_1d
- Component: DepthBelowHighTimesVolatilityComponent: max(0, H − close[t]) / H × 100 × s, where H is the highest of close[t-19 .. t] and s is the std (ddof 1) of the 30 one-bar returns close[j]/close[j-1] − 1 ending at bar t; it is 0 at a new closing high and grows with the percent slip and with the recent daily swing (closes only) | measures: situation
