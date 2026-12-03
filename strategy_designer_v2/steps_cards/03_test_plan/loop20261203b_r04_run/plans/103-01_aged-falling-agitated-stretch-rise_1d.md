---
idea: 103-01_aged-falling-agitated-stretch-rise
brief: 103_falling-agitated-stretch-age-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin in a falling, agitated market -> kept: the falling agitated regime that step 3's code adds.
- Comparison: the age of the current falling, agitated stretch, from young to old -> replaced: no component counts the days in the combined stretch.
- Outcome: a larger rise over the next 5 days -> kept: 5 bars on daily bars, long only.
- Verdict transfer: no: a test that grades by the trend's age alone, or by the mean of the two ages, does not measure the stretch's age, so its verdict would not carry to the idea.
Reason: The age of a falling, agitated stretch is the smaller of two run lengths: days below the 200-day mean, and days with the 90-day swing above its yearly median. The two separate age components cannot be combined into their minimum, because a config can only take a weighted mean of components, and their mean or either one alone is a different quantity.
