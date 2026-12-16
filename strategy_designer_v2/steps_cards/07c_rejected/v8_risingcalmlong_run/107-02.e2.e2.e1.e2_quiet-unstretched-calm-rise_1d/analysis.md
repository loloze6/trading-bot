---
line: 7.c no effect
backtest: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d
idea tested: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3906 USD
---
## Findings
- **F1:** In rising calm markets the plan's forecast did not predict the 20-day excess return (slope t -0.74 on 135 grid cases in the verdict; t +1.70 on 54 cases in my own grid), and the unusual move per case was -1.28 % (t -0.62, 113 days), so the tested combination shows no effect.
- **F2:** The "smaller 20-day rise" half of the idea points the wrong way: in rising calm, cases in the lowest tercile of the past 20-day rise earned -0.4 % excess over the next 20 days and -0.6 % over the next 10, against +9.3 % and +5.9 % for the middle tercile and +3.9 % and +3.3 % for the top tercile (14 to 30 cases each).
- **F3:** The 20-day rise measured in units of its own daily swing (a steady rise rather than a large one) carries a positive slope on the excess forward return in rising calm: t +1.89 over 5 days (181 cases) and t +1.48 over 10 days (89 cases). That is the right sign for the brief's steadiness thesis, but it is below t 2.
- **F4:** The "quiet" half shows up as the coin's absolute 20-day daily swing, not as its ratio to the usual swing. Over the next 20 days the excess return falls as the 20-day swing rises (slope -5.64, t -2.59, corr -0.37, 43 cases), while the swing ratio is not significant (t -0.96, 30 cases).
- **F5:** The share of up days alone adds nothing in rising calm: slope t +0.57, +0.60 and +0.43 at 5, 10 and 20 days. With the 20-day rise held fixed it stays weak (t +0.34 at 10 days, +0.92 at 20 days). The top up-share tercile earned +3.3 % excess over 20 days against +5.6 % for the bottom one (14 to 15 cases each).
- **F6:** The recent 5-day rise predicts more over the next 5 to 10 days in rising calm (t +1.60 at 5 days on 209 cases, t +1.84 at 10 days on 98 cases). This is continuation, not the reversal the "small rise" part assumed.
- **F7:** Rising calm cases beat holding overall: +3.5 % excess over 20 days (54 cases) against -0.7 % outside the regime (265 cases). The gain sits mostly in BTC and ETH (+6.0 % and +5.6 %, 21 and 20 cases) and was negative in 2021 (-5.8 %, 12 cases). This is the regime's drift that makes the book pay, not the idea.

## Ideas
- `107-02.e2.e2.e1.e2.c1_steady-climb-continues` (from F2, F3, F6): In a rising, calm market, the larger a coin's rise over its last 20 days measured against its own daily swing over those 20 days (a steady climb rather than a few large jumps), the more the coin rises over the next 10 days.
- `107-02.e2.e2.e1.e2.c2_quiet-coins-rise-more` (from F4, F1): In a rising, calm market, the smaller a coin's daily swing over its last 20 days, the more the coin rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
