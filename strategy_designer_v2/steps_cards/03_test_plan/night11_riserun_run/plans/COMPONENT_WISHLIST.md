# Component wish list

One block per idea that needs components the catalogue does not have.

## 092-01.e1.e1.e2_calm-long-run-pause-continuation_4h
- Component: BrokenUpRunLengthRank: from closes only. At each bar it gives the length in bars of the most recently completed run of higher closes, the run that bar t's down close breaks or the latest one before it. The length is expressed as its rank (0 to 1) among the completed up-runs of the prior 365 days. The value is carried on every bar, so it is never mostly zero. It grows as the broken run is longer than the coin's usual runs, which makes it usable both for an "unusually long" regime rule (for example a rank at or above 0.9) and as a graded forecast after standardise. | measures: situation
