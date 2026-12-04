---
idea: 107-02_climax-volume-quick-normalisation
brief: 107_falling-agitated-climax-volume-fade
data-instruments: BTC, TRX, XMR, AAVE, FIL, DOGE, GRT, ATOM, LTC, DOT, BCH, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: bb4aa76eb5fd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a volume climax far above the 20-day average, then the price stays above that day's low, in a falling agitated market. -> kept: the regime is added by code; a veto on `ClimaxVolumeFadeComponent` (2x the prior 20-day mean, closes holding the climax low) and `ClimaxVolumeNormalisationSpeedComponent` > 0 keeps the rest.
- Comparison: the fewer days volume took to fall back to its 20-day average, the larger the rise. -> kept only as a step: `ClimaxVolumeNormalisationSpeedComponent` gives just four levels (1/2, 1/3, 1/4, 1/5), so the forecast jumps between fixed levels.
- Outcome: the coin rises over the next 5 days. -> kept: long only, held 5 bars on daily bars.
- Verdict transfer: no: the forecast cannot follow the speed of normalisation, because no component measures that speed on a continuous scale, so the idea's grading is not tested.
Reason: The days volume took to return to its 20-day mean after a climax exist only as `ClimaxVolumeNormalisationSpeedComponent`, a regime measure with four levels that is zero on most bars. Standardised, it sits at the +20 cap on every bar of the situation: an on/off position, refused by the graded rule. Swapping in `ClimaxVolumeFadeComponent`'s log fade would measure the depth of the fade, not its speed in days, which is a replacement. No combination in the catalogue gives a continuous normalisation time.
