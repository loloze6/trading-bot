# Component wish list

One block per idea that needs components the catalogue does not have.

## 063-01.d2.e1.e1.e1.e1.e1.e2.e1_recent-big-day-continues_1d
- Component: LargestScaledRiseInWindowComponent: max over i = t-4 .. t of max(0, close[i]/close[i-1] - 1) / s, from closes, where s is the std (ddof 1) of the 20 one-bar returns ending at bar t; it is 0 when no bar of the window rose and grows continuously with the size of the window's biggest up-day in usual daily swings | measures: situation
