# Component wish list

One block per idea that needs components the catalogue does not have.

## 133-03_negative-autocorrelation-reversal_1d
- Component: AutocorrelationWeightedReversal: from closes, ρ = the lag-one autocorrelation of the last 60 one-bar returns, r = the last bar's return scaled by the std of those returns; outputs −r × max(0, −ρ). It is signed against the last move, 0 when ρ ≥ 0, and grows with the size of the move and the depth of the negative coefficient | measures: outcome
