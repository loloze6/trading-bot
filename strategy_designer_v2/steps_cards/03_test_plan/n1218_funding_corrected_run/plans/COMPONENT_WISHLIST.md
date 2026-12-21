# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-05.g2_extreme-funding-either-way-rises_1d
- Component: FundingRateDeviationZComponent: abs(funding_rate[t] − mean(funding_rate[t-59..t])) / std (ddof 1) of funding_rate[t-59..t], from the `funding_rate` feed column; never negative, 0 when funding sits at its 60-day mean, growing with its distance from that mean in usual swings, on either side | measures: situation
