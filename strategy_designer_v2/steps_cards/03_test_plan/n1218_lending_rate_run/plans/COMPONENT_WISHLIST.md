# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-01.a1_leverage-cost-continuation-more-coins_1d
- Component: LendingRateRelativeToPastComponent: from the `bitfinex_usd_lending` feed, the rate at bar t divided by its mean over bars t-90 .. t-1, minus 1 (or its z-score over those 90 days), signed and continuous, 0 at the usual level and growing as the rate rises above its own 90-day past; for a regime rule (gt 0) and as a graded forecast input | measures: comparison
