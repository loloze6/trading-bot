---
line: 7.g patterns
backtest: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market_1d
idea tested: 114-02.g1.b1.b2_sharp-fall-rebound-rising-market
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4603 USD
---
## Findings
- **F1:** On down days, the next-day return above the coin's normal drift followed the size of the day's volume against its own past 20 days rather than the depth of the fall. Across all regimes it was +1.49 % after deep falls (more than one usual daily swing) on volume more than 1 sd above normal (t 2.65, 287 cases, 152 days). It was +1.91 % after shallow falls on such volume (t 2.68, 199 cases, 152 days). Shallow falls on below-normal volume gave −0.18 % (t −0.87, 1592 cases), and deep falls on volume 0 to 1 sd above normal gave +0.09 % (t 0.18, 315 cases).
- **F2:** Weighting each down day by its fall in usual swings times its positive volume surprise gave a next-day excess of +1.65 % on all regimes (t 2.12, 1425 cases, 667 days). This is larger than weighting by the fall alone, +0.94 % (t 2.10, 3193 cases). Outside the rising regime the volume-weighted figure was +1.79 % (t 1.51, 775 cases), so the effect is not confined to rising markets.
- **F3:** Inside the rising regime the same split holds. Deep falls on volume more than 1 sd above normal gave +1.71 % (t 2.54, 134 cases, 85 days), and shallow ones +2.30 % (t 2.22, 95 cases). Deep falls on volume 0 to 1 sd above normal gave +0.91 % (t 1.51). The tested idea's fall-only weighting gave +1.46 % (t 1.85, 1505 cases).
- **F4:** Split by year, deep high-volume falls gave a positive next-day excess in 4 of 6 years: 2017 +2.59 %, 2020 +1.80 % (t 1.97), 2021 +0.85 %, and 2016 +0.38 % (t 0.21, 27 cases). They were near zero or negative in 2018 (−0.04 %, 104 cases) and 2019 (−0.74 %, 90 cases). Split by coin, they were positive on 7 of the 10 coins, with XMR at +1.39 % (t 3.04, 131 cases) and ETH at +0.94 % (t 1.79, 172 cases).
- **F5:** Falls that closed in the lowest quarter of the day's range were followed by +1.76 % (t 1.86, 506 cases). Falls that closed in the top quarter were followed by −1.90 % (t −1.38, 47 cases).
- **F6:** The brief's theme does not stand out from chance. The same-day excess return was +0.61 % on the first three days of the month (t 1.57, 715 cases) and +0.68 % on the last day (t 1.34, 260 cases). Volume on those days was lower than usual, not heavier: log volume against its 28-day median was −0.075 and −0.081, against +0.042 on other days. That contradicts the brief's volume claim.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.g1.b1.b2.g1_heavy-volume-down-day-rebound` (from F1, F2, F4): The heavier a coin's volume on a down day relative to its own volume over the past 20 days, the more its price rises over the next day.
- `114-02.g1.b1.b2.g2_rising-heavy-volume-fall-rebound` (from F2, F3): In a rising market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, multiplied by how far that day's volume exceeds its own past 20 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
