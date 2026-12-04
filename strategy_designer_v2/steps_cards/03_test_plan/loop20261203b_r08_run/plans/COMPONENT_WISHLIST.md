# Component wish list

One block per idea that needs components the catalogue does not have.

## 107-01_up-day-share-continuation_1d
- Component: UpCloseShare: the share of the last `period` bars i (bar t included) with close[i] > close[i-1], from closes only, with form "share" (0 to 1) or "centred" (share − 0.5, −0.5 to +0.5); it grows by 1/`period` with each further up close in the window, continuously graded and with no gate on the window's net move | measures: situation

## 107-03_unusual-up-day-share-rise_1d
- Component: UpCloseShareExcessComponent: from closes only. A bar is an up close when close[i] > close[i-1]. The output is the share of up closes over the last `short_period` bars (20) minus the share over the last `long_period` bars (90), bar t included in both. It is signed, from -1 to +1, and grows continuously as the recent share rises above the long one. | measures: situation

## 107-02.e2_recent-up-close-share-continuation_1d
- Component: UpCloseShare: the number of bars i in t-`period`+1 .. t with close[i] > close[i-1], divided by `period` (bar t included, read from closes only), on every bar whatever the net move; a `form` "centred" option subtracts 0.5; the value grows by 1/`period` with each further up close in the window | measures: situation
