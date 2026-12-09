# The own-results protection over windows fixed in advance: a horizon or a fit? (2026-12-09)

(Written before any session runs, the designer. The operator: "Go for the window curve, splitted in as many session as
possible".)

## Purpose
The per-strategy own-results protection (halve all of a strategy's positions while its own last N days, all coins
together, are in loss) gave the best result of the protections tested at N = 60 days (`PROTECT_OWN_RESULTS_STRATEGY_RUN.md`,
branch `protect-own-results-strategy`: Calmar 2.711 to 3.123 all years, 1.521 to 1.753 on 2022-26; worst fall at the
factors 21.38 % to 17.03 %), but failed at N = 30 (Calmar 2.397 / 1.349). Is there a horizon (a band of windows that
helps), or was 60 a fit?

## The windows (fixed here, read as a curve, never to choose one)
30 (known), 45, 60 (known), 90, 120, 180 days. One session per new window (45, 90, 120, 180), and one session that
breaks the 60-day result down strategy by strategy. The same frame as `PROTECT_OWN_RESULTS_STRATEGY_RUN.md`.

## Expected outcomes (fixed before reading)
"Helps" for a window = Calmar above the baseline on all years AND on 2022-26, and the worst fall at the factors lower.
1. **A horizon:** 60, 90, 120 and 180 all help (4 of 4), whatever 30 and 45 do. Then "a strategy that has not paid for
   two to six months holds less" is a candidate component for the research to build and judge properly.
2. **A fit:** at most one of 90, 120, 180 helps. Then 60 was luck; the protection is dropped.
3. **Partial:** two of 90, 120, 180 help. Then the per-strategy breakdown decides whether the effect is carried by a few
   strategies (fragile) or most of them.

## Reading
(below, after the sessions report)
