---
line: 7.g patterns
backtest: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout_4h
idea tested: 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4750 USD
---
## Findings
- **F1:** The brief's own situation shows no reversal. Bars that pierce the prior 24-hour extreme and close back inside on heavy volume have a long-signed excess 3-bar return near zero. Above the high it is −0.04 % (t −0.23, 1230 cases, 688 days). Below the low it is −0.005 % (t −0.02, 1140 cases, 591 days). On light volume the two read −0.16 % (t −1.02) and −0.10 % (t −0.66).
- **F2:** Among 4h up bars on the non-overlapping grid, the excess return over the next 12 hours rises steadily with the bar's volume against its prior 30-bar mean. By quintile, lightest first, it reads −0.35 % (t −2.87, 1137 days), −0.23 % (t −2.03), −0.04 %, −0.02 % and +0.63 % (t 3.00, 1028 days). Light-volume up bars are followed by a fall.
- **F3:** Down bars by volume quintile show no such grading. The quintiles read +0.02 %, +0.01 %, +0.01 %, −0.09 % and −0.09 %, with every |t| under 0.7. The light-volume fade belongs to up bars only.
- **F4:** Heavy closes below the prior 24-hour low continue lower in their heaviest volume quartile. The excess return is −0.75 % (t −2.48, 381 cases, 192 days), against +0.16 %, +0.06 % and −0.01 % in the lighter quartiles. It repeats on the other two grid offsets (−0.77 % t −1.57, −0.84 % t −1.74). The slope of the excess return on log volume ratio is negative on all three offsets (−6.4, −1.2 and −7.3 ×10⁻³).
- **F5:** That heaviest-volume downside break is concentrated in calm agitation. There it reads −1.29 % (t −3.50, 146 cases, 87 days), against −0.59 % (t −0.92) when agitated. It is negative in 5 of 6 years and strongest on BTC (−1.20 %, t −3.93), BCH (−1.82 %, t −2.73) and LTC (−1.00 %, t −2.04).
- **F6:** The tested upside breakout's edge sits in the bars opening at 12:00 UTC: +1.20 % (t 3.02, 932 cases). Breakouts opening at 00:00 UTC read −0.15 % (t −0.59, 729 cases). By regime the edge is clearest in rising agitated (+0.59 %, t 2.07) and is negative in both choppy regimes (−0.23 % and −0.25 %). This confirms the tested idea's session split; it suggests nothing new.

## Ideas
- `133-01.c1.g2.b1.b2.g2.g1_calm-heavy-low-break-continues` (from F4, F5, F1): In a calm market, a 4-hour bar that closes below the lowest low of the coin's previous 24 hours on heavy volume is followed by a further fall over the next 12 hours. The fall is larger the heavier that bar's volume is against its bars of the previous five days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.g2.b1.b2.g2.g2_thin-volume-up-bar-fades` (from F2, F3): After a 4-hour bar that closes higher than it opened the bar before, the price falls over the next 12 hours. The fall is larger the lighter that bar's volume is against the coin's bars of the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
