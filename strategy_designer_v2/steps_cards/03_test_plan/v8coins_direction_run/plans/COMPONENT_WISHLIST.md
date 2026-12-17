# Component wish list

One block per idea that needs components the catalogue does not have.

## 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d
- Component: SlideAfterSharpFallDiscountedByPriorFallComponent: with e = t-2, s = std (ddof 1) of the 20 one-bar returns ending at bar e, and the gate: (close[e]/close[e-1] - 1)/s <= -k (k = 2). Inside the gate it outputs max(0, (close[e] - close[t])/close[e]/s) x 1/(1 + max(0, -(close[e-1]/close[e-61] - 1)) x 100); outside it, 0. It reads closes only. It is never negative and grows as the close slides further below the fall day's close in usual daily moves, and shrinks as the 60-day fall before the fall day deepens. It is used with `negate` for a short-only forecast. | measures: comparison
