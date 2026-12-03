---
line: 7.b inconclusive
backtest: 050-01.b1.b1_large-calm-downtrend-falls-continue_1d
idea tested: 050-01.b1.b1_large-calm-downtrend-falls-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2275 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. The unusual move is +1.31 % per case over 5 days, with t 1.49 on 187 case-days and 282 cases, and the larger-forecast half beats the smaller half by +1.82 %. In the explore half I rebuilt it on 45 cases over 32 days at +3.86 % per case, t 1.96, hit rate 64 %.
- **F2:** The test ran on fewer coins than the data offers. Only BTC, LTC, XMR, XRP and ADA appear in the explore record (45 cases; ADA and XRP 1 each). FIL, GRT, ALGO and ATOM have no data at all. ETH, ZEC, LINK, TRX, UNI, SOL, AVAX, NEAR, SUI, TAO and ONDO are available in the listed folds but were not used. So the 187 case-days are a small sample of what the falling calm regime offers.
- **F3:** The effect points the same way on every coin with enough cases, so it is not one coin's artefact: LTC +4.94 % (23 cases, t 2.43), XMR +4.67 % (6 cases, t 1.62), BTC +3.04 % (14 cases, t 0.95).
- **F4:** The effect is uneven across periods, which is what a sample this small looks like. 2018 carries it (27 cases, +7.66 %, t 3.60). 2019 is −2.82 % (10 cases, t −0.58) and 2016 is −0.89 % (4 cases). The year with most cases is clearly positive and no year is clearly negative.
- **F5:** The continuation grows with the horizon past the plan's 5 days. At 1, 3, 5 and 10 days the unusual move is +0.80 %, +1.22 %, +3.86 % and +6.65 % (t 0.66, 0.74, 1.96, 2.56). Its link to the size of the scaled fall becomes graded at 10 days (Spearman −0.23, against −0.05 at 5 days). The 5-day horizon catches the move early, but the test itself is short of the bar for lack of cases.

## Ideas
- `050-01.b1.b1.b1_calm-downtrend-falls-more-coins` (from F1, F2, F3, F4): In a falling, calm market, a coin whose fall over the last 7 days is large against its 30-day daily-return swing keeps falling over the next 5 days. The further fall grows with how many units of its usual daily swing the 7-day fall spans, and it is concentrated in the falls of more than about one week's usual swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
