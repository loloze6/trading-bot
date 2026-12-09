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

## Reading (the designer, 2026-12-09; branches `protect-own-window-45`, `-90`, `-120`, `-180`, `protect-own-by-strategy`)
**Outcome 2: a fit.** None of 90, 120, 180 helps (rule: at most one).
| Window (days) | Calmar all / 2022-26 | Worst fall at the factors | Yearly at the accepted fall, all / 2022-26 | Helps? |
|---|---|---|---|---|
| none | 2.711 / 1.521 | 21.38 % | 46.7 / 26.2 % | - |
| 30 | 2.397 / 1.349 | 20.36 % | 39.5 / 22.3 % | no |
| 45 | 2.827 / 1.546 | 18.54 % | 46.7 / 25.4 % | yes (barely) |
| 60 | 3.123 / 1.753 | 17.03 % | 52.2 / 29.0 % | yes |
| 90 | 2.207 / 1.154 | 23.51 % | 35.6 / 18.4 % | no |
| 120 | 2.507 / 1.301 | 21.48 % | 41.8 / 21.7 % | no |
| 180 | 2.457 / 1.276 | 21.35 % | 41.8 / 21.7 % | no |
**Strategy by strategy (60 days):** the gain rests on a few strategies: 018-05 alone gives 83 % (all years) and 96 %
(2022-26) of it; the top 3 (018-05, 031-01.g1.g1.g2.g1.d1, 001-01) 150 % and 184 %; the other 12 together lower Calmar.
The rule acts about as often on every strategy (29 to 56 % of held days); it helps only where a strategy's losses
lasted (018-05 earns -0.4 % a year on its halved days against 11.3 % on the others).
**What it means.** The own-results protection is not a general protection: at 60 days it happens to cut 018-05, the
strategy whose edge reversed after 2022 (`RISE_BREAKS_RUN.md`: after the market's worst days, +66 bps a day before 2022,
-15 since; `WORST_FALLS_RUN.md`: among the top 4 losers in 12 of 13 falls). The question it leaves is about one
strategy, not a component.
