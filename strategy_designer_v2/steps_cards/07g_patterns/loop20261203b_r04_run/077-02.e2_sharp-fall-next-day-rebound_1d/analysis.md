---
line: 7.g patterns
backtest: 077-02.e2_sharp-fall-next-day-rebound_1d
idea tested: 077-02.e2_sharp-fall-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3856 USD
---
## Findings
- **F1:** In falling agitated coin-days (454 in the explore half), the forward return grows with how long the coin has been in that regime. The slope t is 1.78 at 1 day (452 cases), 1.55 at 3 days (150 cases), 2.34 at 5 days (91 cases, 37 days) and 2.06 at 10 days (45 cases, 18 days). From youngest to oldest quartile the 5-day excess return rises from -3.22 % to +0.99 %, +4.64 % and +3.77 %, and the 10-day excess from -7.38 % to +4.88 %, +9.46 % and +5.02 %. It is the only angle that points the same way at every horizon, but about 40 slopes were examined, so it only just stands out.
- **F2:** The tested idea's own measure, the one-day fall in 20-day standard deviations, has no reliable graded relation to the next day inside the regime. Its next-day slope t is -1.46 (the idea's direction, under 2), with the deepest-fall quintile at +1.83 % and the others between -0.18 % and +0.45 %. At 3 and 5 days the slope t is -0.20 and 1.03. This agrees with step 5's t of 0.72 and its unusual move of +0.03 % against a cost of 0.33 %.
- **F3:** Being in the falling agitated regime at all carries a positive but uncertain excess return. It is +0.23 % at 1 day (t 0.76, 185 days), +0.80 % at 3 days (t 0.98), +1.51 % at 5 days (t 0.88) and +2.76 % at 10 days (t 0.59). The total moves are +0.58 %, +1.74 %, +3.12 % and +6.02 %, larger than one trade's 0.33 % cost from 3 days on.
- **F4:** No other angle stands out at 1, 3 or 5 days: every slope t is under 1.7. This covers:
- **F5:** On the explore half the book's non-zero days are positive in each of the four windows where it traded: +4.4 bps (w10, 27 days), +26.6 (w13, 57), +30.4 (w14, 89) and +33.9 (w17, 117). Step 6's negative Sharpe over all windows therefore comes from the check half.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `077-02.e2.g1_aged-agitated-decline-rebound` (from F1, F3, F2): In a falling, agitated market, the longer the coin's close has stayed below its 200-day mean without crossing it, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
