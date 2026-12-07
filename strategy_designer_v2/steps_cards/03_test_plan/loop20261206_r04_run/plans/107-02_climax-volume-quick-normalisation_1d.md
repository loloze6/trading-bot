---
idea: 107-02_climax-volume-quick-normalisation
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day with volume far above its 20-day average, the price since holding above that day's low -> kept: regime rules on `ClimaxVolumeFadeComponent` (2x its prior 20-day mean, closes at or above the climax low) and `ClimaxVolumeNormalisationSpeedComponent` above 0 (volume back at its average).
- Comparison: the fewer days volume took to fall back to its 20-day average, the larger the rise -> replaced: the only component for it, `ClimaxVolumeNormalisationSpeedComponent`, is a regime measure that steps between about four fixed levels, so it cannot be a graded forecast.
- Outcome: the coin rises over the next 5 days -> kept: a long position held 5 bars, judged against holding the coin.
- Verdict transfer: no: with the strength replaced, for example by the log volume fade, a result would test volume shrinkage, not how many days volume took to normalise.
Reason: The situation can be built as a regime, but the idea's strength cannot. On daily bars the only measure of it is `ClimaxVolumeNormalisationSpeedComponent`, which takes about four fixed values (1/(1+d), d from 1 to 4), and the catalogue marks it as not a forecast source. No composition of the catalogue gives a continuous reading of how fast volume returned to its average after a climax whose low held.
