# The diagnosis set's facts

Portfolio: `/home/user/trading-bot/trading-bot/portfolios/v8_24coins/portfolio.json`. Each section: one comparison of the diagnosis set (`reasoning/diagnosis/helper/diagnosis_set.json`); counts always shown.

## the_portfolio_gap
*The gap (common/portfolio_gap.md), written by code from falls_by_box and loss_days_by_box: where the portfolio's falls come from, by market state (the coin's regime at the previous close), its loss in points of return over its deepest falls (each fall one case), the largest first.*

| market state | loss over the deepest falls (points) | falls lost in | points by side held | points on days of loss |
|---|---|---|---|---|
| rising calm | 24.11 | 5 of 5 | flat -1.75, long -22.63, short +0.26 | -100.09 |
| choppy calm | 17.52 | 3 of 5 | flat -0.25, long -17.57, short +0.31 | -146.88 |
| unknown | 15.12 | 3 of 5 | flat -0.95, long -14.06, short -0.11 | -212.59 |
| falling calm | 6.49 | 2 of 5 | flat -0.93, long -8.27, short +2.71 | -111.30 |
| rising agitated | 4.13 | 2 of 5 | flat -0.01, long -4.16, short +0.04 | -116.07 |
| choppy agitated | 3.38 | 2 of 5 | flat -0.04, long -4.00, short +0.66 | -34.36 |
| falling agitated | 0.09 | 1 of 5 | flat +0.18, long -0.43, short +0.16 | -40.19 |

## by_year
*When: the portfolio's result each year, against holding the same coins.*

*tables*
*all*
*rows*
| year | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| 2016 | portfolio | 363 | 3 | 363 | 0.4744 | 2.642 | -2.167 | 1 |
| 2017 | portfolio | 362 | 3 | 362 | 1.459 | 77.46 | -76 | 1 |
| 2018 | portfolio | 362 | 3 | 362 | 0.2238 | -0.8482 | 1.072 | 1 |
| 2019 | portfolio | 362 | 3 | 362 | 0.2973 | 0.1082 | 0.1891 | 1 |
| 2020 | portfolio | 363 | 3 | 363 | 1.056 | 1.866 | -0.8103 | 1 |
| 2021 | portfolio | 362 | 3 | 362 | 0.6655 | 3.839 | -3.174 | 1 |
| 2022 | portfolio | 362 | 3 | 362 | 0.01966 | -0.7843 | 0.8039 | 1 |
| 2023 | portfolio | 362 | 3 | 362 | 0.629 | 1.732 | -1.103 | 1 |
| 2024 | portfolio | 363 | 3 | 363 | 0.7857 | 0.7289 | 0.05682 | 1 |
| 2025 | portfolio | 362 | 3 | 362 | -0.004599 | -0.5196 | 0.515 | 1 |
| 2026 | portfolio | 241 | 2 | 241 | -0.004158 | -0.2481 | 0.2439 | 1 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0

## market_portfolio
*When: the portfolio's result in windows where the market rose or fell, against holding, over all years.*

*tables*
*all*
*rows*
| market | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| down | portfolio | 1813 | 15 | 1813 | 0.0002955 | -0.002041 | 0.002337 | 1 |
| up | portfolio | 2051 | 17 | 2051 | 0.001803 | 0.006356 | -0.004552 | 1 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0

## market_strategies
*In whom: each strategy's Sharpe in up and down windows against holding the same coins, over all years; how many beat holding (sign test across strategies).*

*tables*
*all*
*rows*
| market | strategy | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| down | 001-01.a1.c1 | 001-01.a1.c1 | 1813 | 15 | 1813 | -0.6208 | -0.8542 | 0.2334 | 1 |
| down | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 1813 | 15 | 1813 | 0.4637 | -0.8542 | 1.318 | 1 |
| down | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 1813 | 15 | 1813 | 0.5901 | -0.7866 | 1.377 | 1 |
| down | 018-05.b1 | 018-05.b1 | 1813 | 15 | 1813 | -0.5799 | -0.8515 | 0.2716 | 1 |
| down | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 1813 | 15 | 1813 | 0.7702 | -0.8045 | 1.575 | 1 |
| down | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 1813 | 15 | 1813 | 0.7277 | -0.8515 | 1.579 | 1 |
| down | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 1813 | 15 | 1813 | 0.9154 | -0.8542 | 1.77 | 1 |
| down | 031-01.g1 | 031-01.g1 | 1813 | 15 | 1813 | 0.4433 | -0.8542 | 1.297 | 1 |
| down | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 1813 | 15 | 1813 | 0.6268 | -0.8313 | 1.458 | 1 |
| down | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 1813 | 15 | 1813 | 0.6565 | -0.8542 | 1.511 | 1 |
| down | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 1813 | 15 | 1813 | 0.6801 | -0.8962 | 1.576 | 1 |
| down | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 1813 | 15 | 1813 | 0.1141 | -0.8193 | 0.9334 | 1 |
| down | 074-01.b1.d2 | 074-01.b1.d2 | 1813 | 15 | 1813 | 0.8313 | -0.8542 | 1.686 | 1 |
| down | 077-01.b1 | 077-01.b1 | 1813 | 15 | 1813 | 0.3326 | -0.8193 | 1.152 | 1 |
| down | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 1813 | 15 | 1813 | 0.1629 | -0.8515 | 1.014 | 1 |
| up | 001-01.a1.c1 | 001-01.a1.c1 | 2051 | 17 | 2051 | 2.927 | 2.842 | 0.08493 | 1 |
| up | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 2051 | 17 | 2051 | 0.3814 | 2.842 | -2.46 | 1 |
| up | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 2051 | 17 | 2051 | 1.339 | 2.324 | -0.9858 | 1 |
| up | 018-05.b1 | 018-05.b1 | 2051 | 17 | 2051 | 2.557 | 2.644 | -0.08715 | 1 |
| up | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 1931 | 16 | 1931 | 0.9339 | 2.424 | -1.49 | 1 |
| up | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 2051 | 17 | 2051 | 0.2167 | 2.644 | -2.427 | 1 |
| up | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 2051 | 17 | 2051 | 0.9982 | 2.842 | -1.844 | 1 |
| up | 031-01.g1 | 031-01.g1 | 2051 | 17 | 2051 | 1.181 | 2.842 | -1.661 | 1 |
| up | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 2051 | 17 | 2051 | 0.8278 | 2.488 | -1.66 | 1 |
| up | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 2051 | 17 | 2051 | 1.801 | 2.842 | -1.041 | 1 |
| up | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 2051 | 17 | 2051 | 1.399 | 2.543 | -1.144 | 1 |
| up | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 2051 | 17 | 2051 | 1.187 | 2.516 | -1.329 | 1 |
| up | 074-01.b1.d2 | 074-01.b1.d2 | 2051 | 17 | 2051 | -0.4497 | 2.842 | -3.292 | 1 |
| up | 077-01.b1 | 077-01.b1 | 2051 | 17 | 2051 | 0.6167 | 2.516 | -1.899 | 1 |
| up | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 2051 | 17 | 2051 | 2.089 | 2.83 | -0.7412 | 1 |
*tests*
| market | strategy | lower | higher | ties | higher_share | p | members |
|---|---|---|---|---|---|---|---|
| down | 001-01.a1.c1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 011-01.b2.b1.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 011-01.b2.b2.b1.d3.b1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 018-05.b1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 026-03.d3.d1.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 026-04.b2.d1.d2.d2 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 030-03.b1.b2.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 031-01.g1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 031-01.g1.g1.g1.g3 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 031-01.g1.g1.g2.g1.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 032-01.b1.b1.e2.d1.d1.d2 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 067-02.b1.b1.d3 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 074-01.b1.d2 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 077-01.b1 | 0 | 1 | 0 | 1 | 1 | 1 |
| down | 092-01.e1.e1.e1 | 0 | 1 | 0 | 1 | 1 | 1 |
| up | 001-01.a1.c1 | 0 | 1 | 0 | 1 | 1 | 1 |
| up | 011-01.b2.b1.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 011-01.b2.b2.b1.d3.b1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 018-05.b1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 026-03.d3.d1.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 026-04.b2.d1.d2.d2 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 030-03.b1.b2.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 031-01.g1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 031-01.g1.g1.g1.g3 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 031-01.g1.g1.g2.g1.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 032-01.b1.b1.e2.d1.d1.d2 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 067-02.b1.b1.d3 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 074-01.b1.d2 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 077-01.b1 | 1 | 0 | 0 | 0 | 1 | 1 |
| up | 092-01.e1.e1.e1 | 1 | 0 | 0 | 0 | 1 | 1 |
*checks*
- parts_sum_vs_book_daily: 0

## coin_age_strategies
*In whom: each strategy's Sharpe on the coins with data before 2022 (old) and the others (new), against holding the same coins, over all years; how many beat holding (sign test across strategies).*

*tables*
*all*
*rows*
| coin_age | strategy | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| old | 001-01.a1.c1 | 001-01.a1.c1 | 3864 | 32 | 3864 | 1.857 | 1.046 | 0.8115 | 1 |
| old | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 3864 | 32 | 3864 | 0.3727 | 1.046 | -0.6733 | 1 |
| old | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 3864 | 32 | 3864 | 1.031 | 0.8625 | 0.1681 | 1 |
| old | 018-05.b1 | 018-05.b1 | 3864 | 32 | 3864 | 1.329 | 0.9428 | 0.3863 | 1 |
| old | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 3744 | 31 | 3744 | 0.864 | 0.823 | 0.04104 | 1 |
| old | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 3864 | 32 | 3864 | 0.5169 | 0.9428 | -0.4258 | 1 |
| old | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 3864 | 32 | 3864 | 0.9301 | 1.046 | -0.1159 | 1 |
| old | 031-01.g1 | 031-01.g1 | 3864 | 32 | 3864 | 0.9187 | 1.046 | -0.1274 | 1 |
| old | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 3864 | 32 | 3864 | 0.7587 | 0.8803 | -0.1216 | 1 |
| old | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 3864 | 32 | 3864 | 1.374 | 1.046 | 0.3283 | 1 |
| old | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 3864 | 32 | 3864 | 1.076 | 0.8745 | 0.2019 | 1 |
| old | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 3864 | 32 | 3864 | 0.813 | 0.9139 | -0.1009 | 1 |
| old | 074-01.b1.d2 | 074-01.b1.d2 | 3864 | 32 | 3864 | 0.4632 | 1.046 | -0.5828 | 1 |
| old | 077-01.b1 | 077-01.b1 | 3864 | 32 | 3864 | 0.4441 | 0.9139 | -0.4698 | 1 |
| old | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 3864 | 32 | 3864 | 1.344 | 1.041 | 0.3038 | 1 |
*tests*
| coin_age | strategy | lower | higher | ties | higher_share | p | members |
|---|---|---|---|---|---|---|---|
| old | 001-01.a1.c1 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 011-01.b2.b1.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 011-01.b2.b2.b1.d3.b1 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 018-05.b1 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 026-03.d3.d1.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 026-04.b2.d1.d2.d2 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 030-03.b1.b2.d1 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 031-01.g1 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 031-01.g1.g1.g1.g3 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 031-01.g1.g1.g2.g1.d1 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 032-01.b1.b1.e2.d1.d1.d2 | 0 | 1 | 0 | 1 | 1 | 1 |
| old | 067-02.b1.b1.d3 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 074-01.b1.d2 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 077-01.b1 | 1 | 0 | 0 | 0 | 1 | 1 |
| old | 092-01.e1.e1.e1 | 0 | 1 | 0 | 1 | 1 | 1 |
*checks*
- parts_sum_vs_book_daily: 0

## market_regime
*Where: the portfolio's result by the market's regime at the previous close, against holding, over all years.*

*tables*
*all*
*rows*
| market_regime | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| choppy agitated | portfolio | 180 | 10 | 180 | 0.0009296 | 0.00211 | -0.00118 | 1 |
| choppy calm | portfolio | 320 | 19 | 320 | 0.00119 | 0.00166 | -0.0004699 | 1 |
| falling agitated | portfolio | 309 | 12 | 309 | 0.0005629 | 0.002869 | -0.002306 | 1 |
| falling calm | portfolio | 690 | 14 | 690 | 0.0005389 | -0.0004267 | 0.0009657 | 1 |
| rising agitated | portfolio | 872 | 17 | 872 | 0.001483 | 0.005409 | -0.003926 | 1 |
| rising calm | portfolio | 732 | 20 | 732 | 0.001142 | 0.002223 | -0.001082 | 1 |
| unknown | portfolio | 761 | 35 | 761 | 0.001329 | 0.001956 | -0.0006266 | 1 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0

## coin_regime
*Where: the portfolio's result by each coin's own regime at the previous close, against holding, over all years.*

*tables*
*all*
*rows*
| coin_regime | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| choppy agitated | portfolio | 1278 | 42 | 1278 | 0.0002156 | 0.002039 | -0.001824 | 1 |
| choppy calm | portfolio | 1876 | 50 | 1876 | 0.0002902 | 0.0005745 | -0.0002843 | 1 |
| falling agitated | portfolio | 1160 | 28 | 1160 | 0.0001341 | 0.0007804 | -0.0006463 | 1 |
| falling calm | portfolio | 2141 | 32 | 2141 | 0.0002373 | 0.0002966 | -5.933e-05 | 1 |
| rising agitated | portfolio | 1926 | 38 | 1926 | 0.0004312 | 0.002198 | -0.001767 | 1 |
| rising calm | portfolio | 1739 | 41 | 1739 | 0.0004383 | 0.002933 | -0.002495 | 1 |
| unknown | portfolio | 3580 | 37 | 3580 | 0.0003235 | 0.002449 | -0.002126 | 1 |
- tests: []
*checks*
- coin_days_without_regime: 16172
- parts_sum_vs_book_daily: 0

## falls_by_strategy
*In whom: each strategy's share of the losses in the 5 deepest falls, beside its share of the positions.*

*tables*
*all*
*rows*
| fall | strategy | member | share_of_positions | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| fall 1 | 001-01.a1.c1 | 001-01.a1.c1 | 0.1203 | 296 | 4 | 0.2452 |  |  | 1 |
| fall 1 | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0.03516 | 296 | 4 | 0.03359 |  |  | 1 |
| fall 1 | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0.01484 | 296 | 4 | 0.001098 |  |  | 1 |
| fall 1 | 018-05.b1 | 018-05.b1 | 0.1502 | 296 | 4 | 0.2248 |  |  | 1 |
| fall 1 | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0.03621 | 296 | 4 | 0.03762 |  |  | 1 |
| fall 1 | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0.008372 | 296 | 4 | 0.01459 |  |  | 1 |
| fall 1 | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.01389 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | 031-01.g1 | 031-01.g1 | 0.02029 | 296 | 4 | 0.0402 |  |  | 1 |
| fall 1 | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.01773 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0.04077 | 296 | 4 | 0.1396 |  |  | 1 |
| fall 1 | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.3065 | 296 | 4 | 0.06202 |  |  | 1 |
| fall 1 | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0.07281 | 296 | 4 | 0.07683 |  |  | 1 |
| fall 1 | 074-01.b1.d2 | 074-01.b1.d2 | 0.0601 | 296 | 4 | 0.09721 |  |  | 1 |
| fall 1 | 077-01.b1 | 077-01.b1 | 0.004588 | 296 | 4 | 0.001595 |  |  | 1 |
| fall 1 | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.09831 | 296 | 4 | 0.02563 |  |  | 1 |
| fall 2 | 001-01.a1.c1 | 001-01.a1.c1 | 0.1603 | 4 | 1 | 0.1399 |  |  | 1 |
| fall 2 | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0.1018 | 4 | 1 | 0.09704 |  |  | 1 |
| fall 2 | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0.004042 | 4 | 1 | 0.007084 |  |  | 1 |
| fall 2 | 018-05.b1 | 018-05.b1 | 0.2306 | 4 | 1 | 0.3609 |  |  | 1 |
| fall 2 | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0.03218 | 4 | 1 | 0.01662 |  |  | 1 |
| fall 2 | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0.02848 | 4 | 1 | 0.00168 |  |  | 1 |
| fall 2 | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.04379 | 4 | 1 | 0.08129 |  |  | 1 |
| fall 2 | 031-01.g1 | 031-01.g1 | 0 | 4 | 1 | 0 |  |  | 1 |
| fall 2 | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.01539 | 4 | 1 | 0.04075 |  |  | 1 |
| fall 2 | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0 | 4 | 1 | 0 |  |  | 1 |
| fall 2 | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.2211 | 4 | 1 | 0.1087 |  |  | 1 |
| fall 2 | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0.07429 | 4 | 1 | 0.09638 |  |  | 1 |
| fall 2 | 074-01.b1.d2 | 074-01.b1.d2 | 0.00469 | 4 | 1 | 0 |  |  | 1 |
| fall 2 | 077-01.b1 | 077-01.b1 | 0 | 4 | 1 | 0 |  |  | 1 |
| fall 2 | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.08324 | 4 | 1 | 0.04965 |  |  | 1 |
| fall 3 | 001-01.a1.c1 | 001-01.a1.c1 | 0.1176 | 7 | 1 | 0.2382 |  |  | 1 |
| fall 3 | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0.03713 | 7 | 1 | 0.02574 |  |  | 1 |
| fall 3 | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0 | 7 | 1 | 0 |  |  | 1 |
| fall 3 | 018-05.b1 | 018-05.b1 | 0.1832 | 7 | 1 | 0.08404 |  |  | 1 |
| fall 3 | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0 | 7 | 1 | 0 |  |  | 1 |
| fall 3 | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0 | 7 | 1 | 0 |  |  | 1 |
| fall 3 | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.04067 | 7 | 1 | 0.0476 |  |  | 1 |
| fall 3 | 031-01.g1 | 031-01.g1 | 0.01382 | 7 | 1 | 0.01219 |  |  | 1 |
| fall 3 | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.09607 | 7 | 1 | 0.1225 |  |  | 1 |
| fall 3 | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0.1067 | 7 | 1 | 0.1198 |  |  | 1 |
| fall 3 | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.1079 | 7 | 1 | 0.04968 |  |  | 1 |
| fall 3 | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0.1671 | 7 | 1 | 0.1044 |  |  | 1 |
| fall 3 | 074-01.b1.d2 | 074-01.b1.d2 | 0 | 7 | 1 | 0 |  |  | 1 |
| fall 3 | 077-01.b1 | 077-01.b1 | 0 | 7 | 1 | 0 |  |  | 1 |
| fall 3 | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.1298 | 7 | 1 | 0.1958 |  |  | 1 |
| fall 4 | 001-01.a1.c1 | 001-01.a1.c1 | 0.2374 | 6 | 1 | 0.2086 |  |  | 1 |
| fall 4 | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0.03479 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 018-05.b1 | 018-05.b1 | 0.2552 | 6 | 1 | 0.2906 |  |  | 1 |
| fall 4 | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0.02096 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.05428 | 6 | 1 | 0.1048 |  |  | 1 |
| fall 4 | 031-01.g1 | 031-01.g1 | 0.05147 | 6 | 1 | 0.01686 |  |  | 1 |
| fall 4 | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.03496 | 6 | 1 | 0.0762 |  |  | 1 |
| fall 4 | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0.1331 | 6 | 1 | 0.177 |  |  | 1 |
| fall 4 | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.01615 | 6 | 1 | 0.02651 |  |  | 1 |
| fall 4 | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 074-01.b1.d2 | 074-01.b1.d2 | 0 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 077-01.b1 | 077-01.b1 | 0 | 6 | 1 | 0 |  |  | 1 |
| fall 4 | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.1616 | 6 | 1 | 0.09942 |  |  | 1 |
| fall 5 | 001-01.a1.c1 | 001-01.a1.c1 | 0.103 | 2 | 1 | 0.1345 |  |  | 1 |
| fall 5 | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 018-05.b1 | 018-05.b1 | 0.1377 | 2 | 1 | 0.1872 |  |  | 1 |
| fall 5 | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.0813 | 2 | 1 | 0.07755 |  |  | 1 |
| fall 5 | 031-01.g1 | 031-01.g1 | 0.05041 | 2 | 1 | 0.07591 |  |  | 1 |
| fall 5 | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.2055 | 2 | 1 | 0.2046 |  |  | 1 |
| fall 5 | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0.121 | 2 | 1 | 0.1284 |  |  | 1 |
| fall 5 | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.1046 | 2 | 1 | 0.06685 |  |  | 1 |
| fall 5 | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 074-01.b1.d2 | 074-01.b1.d2 | 0 | 2 | 1 | 0 |  |  | 1 |
| fall 5 | 077-01.b1 | 077-01.b1 | 0.1491 | 2 | 1 | 0.04693 |  |  | 1 |
| fall 5 | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.04744 | 2 | 1 | 0.07811 |  |  | 1 |
| outside | 001-01.a1.c1 | 001-01.a1.c1 | 0.1835 | 3549 | 34 | 0 |  |  | 1 |
| outside | 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 0.03884 | 3549 | 34 | 0 |  |  | 1 |
| outside | 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 0.01548 | 3549 | 34 | 0 |  |  | 1 |
| outside | 018-05.b1 | 018-05.b1 | 0.1777 | 3549 | 34 | 0 |  |  | 1 |
| outside | 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 0.02417 | 3429 | 33 | 0 |  |  | 1 |
| outside | 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 0.007501 | 3549 | 34 | 0 |  |  | 1 |
| outside | 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 0.0165 | 3549 | 34 | 0 |  |  | 1 |
| outside | 031-01.g1 | 031-01.g1 | 0.02549 | 3549 | 34 | 0 |  |  | 1 |
| outside | 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 0.01933 | 3549 | 34 | 0 |  |  | 1 |
| outside | 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 0.05191 | 3549 | 34 | 0 |  |  | 1 |
| outside | 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 0.2585 | 3549 | 34 | 0 |  |  | 1 |
| outside | 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 0.04231 | 3549 | 34 | 0 |  |  | 1 |
| outside | 074-01.b1.d2 | 074-01.b1.d2 | 0.03311 | 3549 | 34 | 0 |  |  | 1 |
| outside | 077-01.b1 | 077-01.b1 | 0.0126 | 3549 | 34 | 0 |  |  | 1 |
| outside | 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 0.09308 | 3549 | 34 | 0 |  |  | 1 |
- tests: []
*falls*
| fall | peak | trough | recovered | depth |
|---|---|---|---|---|
| fall 1 | 2025-07-22 | 2026-05-17 |  | 0.1724 |
| fall 2 | 2022-11-05 | 2022-11-09 | 2023-01-14 | 0.1339 |
| fall 3 | 2017-01-04 | 2017-01-11 | 2017-03-15 | 0.1251 |
| fall 4 | 2016-06-16 | 2016-06-22 | 2016-12-22 | 0.1247 |
| fall 5 | 2017-03-16 | 2017-03-18 | 2017-03-30 | 0.1233 |
*checks*
- parts_sum_vs_book_daily: 0

## falls_by_coin
*Where: each coin's share of the losses in the 5 deepest falls, beside its share of the positions.*

*tables*
*all*
*rows*
| fall | coin | member | share_of_positions | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| fall 1 | AAVE | portfolio | 0.03352 | 296 | 4 | 0.06176 |  |  | 1 |
| fall 1 | ADA | portfolio | 0.04153 | 296 | 4 | 0.05629 |  |  | 1 |
| fall 1 | ALGO | portfolio | 0.03156 | 296 | 4 | 0.03945 |  |  | 1 |
| fall 1 | ATOM | portfolio | 0.04581 | 296 | 4 | 0.03998 |  |  | 1 |
| fall 1 | AVAX | portfolio | 0.04094 | 296 | 4 | 0.04754 |  |  | 1 |
| fall 1 | BCH | portfolio | 0.04557 | 296 | 4 | 0.0499 |  |  | 1 |
| fall 1 | BTC | portfolio | 0.08755 | 296 | 4 | 0.01595 |  |  | 1 |
| fall 1 | CRV | portfolio | 0.03027 | 296 | 4 | 0.03837 |  |  | 1 |
| fall 1 | DOGE | portfolio | 0.02361 | 296 | 4 | 0.01562 |  |  | 1 |
| fall 1 | DOT | portfolio | 0.03983 | 296 | 4 | 0.09567 |  |  | 1 |
| fall 1 | ETH | portfolio | 0.04802 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | FIL | portfolio | 0.03038 | 296 | 4 | 0.1049 |  |  | 1 |
| fall 1 | GRT | portfolio | 0.04002 | 296 | 4 | 0.07702 |  |  | 1 |
| fall 1 | INJ | portfolio | 0.03984 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | LDO | portfolio | 0.03475 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | LINK | portfolio | 0.03395 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | LTC | portfolio | 0.04222 | 296 | 4 | 0.0588 |  |  | 1 |
| fall 1 | NEAR | portfolio | 0.03621 | 296 | 4 | 0.05235 |  |  | 1 |
| fall 1 | SHIB | portfolio | 0.03877 | 296 | 4 | 0.09346 |  |  | 1 |
| fall 1 | SOL | portfolio | 0.03804 | 296 | 4 | 0.02966 |  |  | 1 |
| fall 1 | TRX | portfolio | 0.1099 | 296 | 4 | 0 |  |  | 1 |
| fall 1 | UNI | portfolio | 0.02293 | 296 | 4 | 0.02308 |  |  | 1 |
| fall 1 | XLM | portfolio | 0.0312 | 296 | 4 | 0.05195 |  |  | 1 |
| fall 1 | XRP | portfolio | 0.03363 | 296 | 4 | 0.04826 |  |  | 1 |
| fall 2 | AAVE | portfolio | 0.06629 | 4 | 1 | 0.0987 |  |  | 1 |
| fall 2 | ADA | portfolio | 0.0213 | 4 | 1 | 0.003036 |  |  | 1 |
| fall 2 | ALGO | portfolio | 0.06955 | 4 | 1 | 0.09556 |  |  | 1 |
| fall 2 | ATOM | portfolio | 0.04137 | 4 | 1 | 0.04858 |  |  | 1 |
| fall 2 | AVAX | portfolio | 0.04445 | 4 | 1 | 0.04805 |  |  | 1 |
| fall 2 | BCH | portfolio | 0.05632 | 4 | 1 | 0.04671 |  |  | 1 |
| fall 2 | BTC | portfolio | 0.0463 | 4 | 1 | 0.02114 |  |  | 1 |
| fall 2 | CRV | portfolio | 0.04475 | 4 | 1 | 0.01587 |  |  | 1 |
| fall 2 | DOGE | portfolio | 0.02264 | 4 | 1 | 0.03458 |  |  | 1 |
| fall 2 | DOT | portfolio | 0.05095 | 4 | 1 | 0.03916 |  |  | 1 |
| fall 2 | ETH | portfolio | 0.04279 | 4 | 1 | 0.05201 |  |  | 1 |
| fall 2 | FIL | portfolio | 0.04292 | 4 | 1 | 0.03847 |  |  | 1 |
| fall 2 | GRT | portfolio | 0.02669 | 4 | 1 | 0.02229 |  |  | 1 |
| fall 2 | INJ | portfolio | 0.02962 | 4 | 1 | 0.06081 |  |  | 1 |
| fall 2 | LDO | portfolio | 0.01954 | 4 | 1 | 0.02437 |  |  | 1 |
| fall 2 | LINK | portfolio | 0.06527 | 4 | 1 | 0.06164 |  |  | 1 |
| fall 2 | LTC | portfolio | 0.06889 | 4 | 1 | 0.06959 |  |  | 1 |
| fall 2 | SHIB | portfolio | 0.02362 | 4 | 1 | 0.02569 |  |  | 1 |
| fall 2 | SOL | portfolio | 0.05586 | 4 | 1 | 0.1242 |  |  | 1 |
| fall 2 | TRX | portfolio | 0.0724 | 4 | 1 | 0.01512 |  |  | 1 |
| fall 2 | UNI | portfolio | 0.04512 | 4 | 1 | 0.05438 |  |  | 1 |
| fall 2 | XLM | portfolio | 0.02634 | 4 | 1 | 0 |  |  | 1 |
| fall 2 | XRP | portfolio | 0.01703 | 4 | 1 | 0 |  |  | 1 |
| fall 3 | BTC | portfolio | 0.4129 | 7 | 1 | 0.6034 |  |  | 1 |
| fall 3 | ETH | portfolio | 0.4017 | 7 | 1 | 0.1542 |  |  | 1 |
| fall 3 | LTC | portfolio | 0.1855 | 7 | 1 | 0.2425 |  |  | 1 |
| fall 4 | BTC | portfolio | 0.591 | 6 | 1 | 0.3149 |  |  | 1 |
| fall 4 | ETH | portfolio | 0.179 | 6 | 1 | 0.5316 |  |  | 1 |
| fall 4 | LTC | portfolio | 0.23 | 6 | 1 | 0.1536 |  |  | 1 |
| fall 5 | BTC | portfolio | 0.2882 | 2 | 1 | 0.3211 |  |  | 1 |
| fall 5 | ETH | portfolio | 0.2101 | 2 | 1 | 0.4217 |  |  | 1 |
| fall 5 | LTC | portfolio | 0.5017 | 2 | 1 | 0.2572 |  |  | 1 |
| outside | AAVE | portfolio | 0.02165 | 1633 | 15 | 0 |  |  | 1 |
| outside | ADA | portfolio | 0.04836 | 2477 | 22 | 0 |  |  | 1 |
| outside | ALGO | portfolio | 0.0224 | 1995 | 18 | 0 |  |  | 1 |
| outside | ATOM | portfolio | 0.03635 | 2236 | 20 | 0 |  |  | 1 |
| outside | AVAX | portfolio | 0.016 | 1271 | 12 | 0 |  |  | 1 |
| outside | BCH | portfolio | 0.04733 | 2839 | 25 | 0 |  |  | 1 |
| outside | BTC | portfolio | 0.2121 | 3549 | 34 | 0 |  |  | 1 |
| outside | CRV | portfolio | 0.01722 | 1752 | 16 | 0 |  |  | 1 |
| outside | DOGE | portfolio | 0.01659 | 1995 | 18 | 0 |  |  | 1 |
| outside | DOT | portfolio | 0.02294 | 1752 | 16 | 0 |  |  | 1 |
| outside | ETH | portfolio | 0.1251 | 3548 | 35 | 0 |  |  | 1 |
| outside | FIL | portfolio | 0.01769 | 1633 | 15 | 0 |  |  | 1 |
| outside | GRT | portfolio | 0.01883 | 1633 | 15 | 0 |  |  | 1 |
| outside | INJ | portfolio | 0.01461 | 1390 | 13 | 0 |  |  | 1 |
| outside | LDO | portfolio | 0.01181 | 1149 | 11 | 0 |  |  | 1 |
| outside | LINK | portfolio | 0.029 | 1995 | 18 | 0 |  |  | 1 |
| outside | LTC | portfolio | 0.1145 | 3547 | 36 | 0 |  |  | 1 |
| outside | NEAR | portfolio | 0.01069 | 1032 | 9 | 0 |  |  | 1 |
| outside | SHIB | portfolio | 0.0143 | 1271 | 12 | 0 |  |  | 1 |
| outside | SOL | portfolio | 0.0152 | 1390 | 13 | 0 |  |  | 1 |
| outside | TRX | portfolio | 0.04406 | 1873 | 17 | 0 |  |  | 1 |
| outside | UNI | portfolio | 0.01881 | 1633 | 15 | 0 |  |  | 1 |
| outside | XLM | portfolio | 0.05641 | 2720 | 24 | 0 |  |  | 1 |
| outside | XRP | portfolio | 0.04811 | 2837 | 26 | 0 |  |  | 1 |
- tests: []
*falls*
| fall | peak | trough | recovered | depth |
|---|---|---|---|---|
| fall 1 | 2025-07-22 | 2026-05-17 |  | 0.1724 |
| fall 2 | 2022-11-05 | 2022-11-09 | 2023-01-14 | 0.1339 |
| fall 3 | 2017-01-04 | 2017-01-11 | 2017-03-15 | 0.1251 |
| fall 4 | 2016-06-16 | 2016-06-22 | 2016-12-22 | 0.1247 |
| fall 5 | 2017-03-16 | 2017-03-18 | 2017-03-30 | 0.1233 |
*checks*
- parts_sum_vs_book_daily: 0

## by_coin
*Where: the portfolio's result on each coin, against holding it, over all years.*

*tables*
*all*
*rows*
| coin | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| AAVE | portfolio | 1933 | 16 | 1933 | 1.242e-05 | 0.0006564 | -0.000644 | 1 |
| ADA | portfolio | 2777 | 23 | 2777 | 9.836e-05 | 0.001726 | -0.001628 | 1 |
| ALGO | portfolio | 2295 | 19 | 2295 | 3.444e-05 | 0.0008174 | -0.0007829 | 1 |
| ATOM | portfolio | 2536 | 21 | 2536 | 2.317e-05 | 0.001207 | -0.001184 | 1 |
| AVAX | portfolio | 1571 | 13 | 1571 | 3.71e-05 | -0.0003038 | 0.0003409 | 1 |
| BCH | portfolio | 3139 | 26 | 3139 | 4.593e-05 | 0.0006316 | -0.0005857 | 1 |
| BTC | portfolio | 3864 | 32 | 3862 | 0.0002201 | 0.001887 | -0.001667 | 1 |
| CRV | portfolio | 2052 | 17 | 2052 | 3.499e-05 | 0.001687 | -0.001652 | 1 |
| DOGE | portfolio | 2295 | 19 | 2295 | 5.917e-05 | 0.004175 | -0.004116 | 1 |
| DOT | portfolio | 2052 | 17 | 2052 | 3.097e-05 | -5.705e-05 | 8.802e-05 | 1 |
| ETH | portfolio | 3863 | 33 | 3862 | 0.0002214 | 0.003156 | -0.002935 | 1 |
| FIL | portfolio | 1933 | 16 | 1933 | 2.031e-05 | -0.001509 | 0.001529 | 1 |
| GRT | portfolio | 1933 | 16 | 1933 | 2.468e-05 | -0.001004 | 0.001029 | 1 |
| INJ | portfolio | 1690 | 14 | 1690 | 2.842e-05 | 0.001304 | -0.001275 | 1 |
| LDO | portfolio | 1449 | 12 | 1449 | 1.533e-05 | 0.000251 | -0.0002357 | 1 |
| LINK | portfolio | 2295 | 19 | 2295 | 4.906e-05 | 0.001646 | -0.001597 | 1 |
| LTC | portfolio | 3862 | 34 | 3860 | 0.0001201 | 0.00176 | -0.00164 | 1 |
| NEAR | portfolio | 1328 | 11 | 1328 | 5.344e-05 | 0.001603 | -0.001549 | 1 |
| SHIB | portfolio | 1571 | 13 | 1571 | 4.795e-05 | 0.0001033 | -5.533e-05 | 1 |
| SOL | portfolio | 1690 | 14 | 1690 | 2.25e-05 | 0.0008021 | -0.0007796 | 1 |
| TRX | portfolio | 2173 | 18 | 2173 | 3.876e-05 | 0.001762 | -0.001724 | 1 |
| UNI | portfolio | 1933 | 16 | 1933 | 2.376e-05 | 0.0003412 | -0.0003174 | 1 |
| XLM | portfolio | 3020 | 25 | 3020 | 8.317e-05 | 0.000813 | -0.0007298 | 1 |
| XRP | portfolio | 3137 | 27 | 3136 | 0.0001022 | 0.002123 | -0.00202 | 1 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0

## by_source_of_return
*In whom: the result by source of return (trend, reversal, seasonality...), over all years.*

*tables*
*all*
*rows*
| source_of_return | member | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|
| none named | 077-01.b1 | 3864 | 32 | 1.614e-05 |  |  | 1 |
| reversal | 011-01.b2.b1.d1 | 3864 | 32 | 2.546e-05 |  |  | 5 |
| reversal | 011-01.b2.b2.b1.d3.b1 | 3864 | 32 | 3.321e-05 |  |  | 5 |
| reversal | 018-05.b1 | 3864 | 32 | 0.0001779 |  |  | 5 |
| reversal | 030-03.b1.b2.d1 | 3864 | 32 | 3.916e-05 |  |  | 5 |
| reversal | 031-01.g1.g1.g1.g3 | 3864 | 32 | 4.279e-05 |  |  | 5 |
| seasonality | 011-01.b2.b1.d1 | 3864 | 32 | 2.546e-05 |  |  | 6 |
| seasonality | 011-01.b2.b2.b1.d3.b1 | 3864 | 32 | 3.321e-05 |  |  | 6 |
| seasonality | 026-03.d3.d1.d1 | 3744 | 31 | 3.189e-05 |  |  | 6 |
| seasonality | 026-04.b2.d1.d2.d2 | 3864 | 32 | 2.254e-05 |  |  | 6 |
| seasonality | 031-01.g1 | 3864 | 32 | 4.343e-05 |  |  | 6 |
| seasonality | 031-01.g1.g1.g2.g1.d1 | 3864 | 32 | 9.98e-05 |  |  | 6 |
| trend | 001-01.a1.c1 | 3864 | 32 | 0.0002637 |  |  | 10 |
| trend | 018-05.b1 | 3864 | 32 | 0.0001779 |  |  | 10 |
| trend | 026-03.d3.d1.d1 | 3744 | 31 | 3.189e-05 |  |  | 10 |
| trend | 026-04.b2.d1.d2.d2 | 3864 | 32 | 2.254e-05 |  |  | 10 |
| trend | 031-01.g1 | 3864 | 32 | 4.343e-05 |  |  | 10 |
| trend | 031-01.g1.g1.g2.g1.d1 | 3864 | 32 | 9.98e-05 |  |  | 10 |
| trend | 032-01.b1.b1.e2.d1.d1.d2 | 3864 | 32 | 0.0001346 |  |  | 10 |
| trend | 067-02.b1.b1.d3 | 3864 | 32 | 3.885e-05 |  |  | 10 |
| trend | 074-01.b1.d2 | 3864 | 32 | 3.226e-05 |  |  | 10 |
| trend | 092-01.e1.e1.e1 | 3864 | 32 | 9.523e-05 |  |  | 10 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0

## trades_vs_random_best_gain
*How: the trades' best close reached, by window market up / down, against a random entry (same coin, side, window, bars held), over all years.*

*tables*
*all*
*rows*
| market | member | baseline_trades | trades | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| down | 001-01.a1.c1 long | 3265 | 3284 | 906 | 321 | 2.712 | 2.365 | 0.3479 | 20 |
| down | 011-01.b2.b1.d1 long | 818 | 818 | 147 | 147 | 1.125 | 0.6075 | 0.5177 | 20 |
| down | 011-01.b2.b1.d1 short | 628 | 628 | 140 | 140 | 2.118 | 1.281 | 0.8375 | 20 |
| down | 011-01.b2.b2.b1.d3.b1 long | 412 | 412 | 85 | 85 | 2.417 | 0.8063 | 1.611 | 20 |
| down | 018-05.b1 long | 3293 | 3293 | 679 | 305 | 5.006 | 5.495 | -0.489 | 20 |
| down | 026-03.d3.d1.d1 long | 228 | 228 | 82 | 82 | 0.5665 | 0.6196 | -0.05309 | 20 |
| down | 026-03.d3.d1.d1 short | 329 | 329 | 93 | 93 | 2.34 | 1.23 | 1.11 | 20 |
| down | 026-04.b2.d1.d2.d2 short | 271 | 271 | 89 | 89 | 3.674 | 0.8767 | 2.797 | 20 |
| down | 030-03.b1.b2.d1 long | 1352 | 1363 | 532 | 338 | 1.068 | -0.03689 | 1.105 | 20 |
| down | 031-01.g1 long | 1625 | 1632 | 200 | 200 | 0.2067 | -0.2715 | 0.4782 | 20 |
| down | 031-01.g1.g1.g1.g3 long | 1264 | 1268 | 409 | 255 | 0.5829 | 0.3642 | 0.2188 | 20 |
| down | 031-01.g1.g1.g2.g1.d1 long | 1387 | 1394 | 193 | 193 | 0.8113 | 0.5997 | 0.2116 | 20 |
| down | 031-01.g1.g1.g2.g1.d1 short | 4 | 4 | 4 | 4 | 5.51 | 6.513 | -1.003 | 20 |
| down | 032-01.b1.b1.e2.d1.d1.d2 long | 1017 | 1022 | 478 | 231 | 4.159 | 4.535 | -0.376 | 20 |
| down | 032-01.b1.b1.e2.d1.d1.d2 short | 2594 | 2625 | 780 | 307 | 5.383 | 5.289 | 0.09385 | 20 |
| down | 067-02.b1.b1.d3 long | 161 | 162 | 117 | 89 | 4.68 | 4.516 | 0.164 | 20 |
| down | 067-02.b1.b1.d3 short | 341 | 345 | 205 | 126 | 4.601 | 4.59 | 0.01075 | 20 |
| down | 074-01.b1.d2 short | 2458 | 2465 | 554 | 348 | 0.3061 | 0.2137 | 0.09237 | 20 |
| down | 077-01.b1 long | 207 | 207 | 112 | 81 | 0.6264 | -0.1272 | 0.7536 | 20 |
| down | 092-01.e1.e1.e1 long | 1468 | 1469 | 628 | 385 | 0.9244 | 1.039 | -0.1149 | 20 |
| up | 001-01.a1.c1 long | 4519 | 4545 | 1187 | 403 | 9.037 | 5.619 | 3.418 | 22 |
| up | 001-01.a1.c1 short | 8 | 8 | 8 | 8 | 6.428 | 4.2 | 2.228 | 22 |
| up | 011-01.b2.b1.d1 long | 699 | 728 | 167 | 167 | 2.087 | 1.305 | 0.7815 | 22 |
| up | 011-01.b2.b1.d1 short | 759 | 765 | 172 | 172 | 1.01 | 0.3519 | 0.6581 | 22 |
| up | 011-01.b2.b2.b1.d3.b1 long | 348 | 356 | 102 | 102 | 2.907 | 1.68 | 1.227 | 22 |
| up | 018-05.b1 long | 4874 | 4878 | 880 | 376 | 7.026 | 7.424 | -0.3982 | 22 |
| up | 026-03.d3.d1.d1 long | 273 | 274 | 77 | 77 | 0.4293 | 0.6737 | -0.2444 | 22 |
| up | 026-03.d3.d1.d1 short | 235 | 241 | 61 | 61 | 0.6295 | 0.8004 | -0.1709 | 22 |
| up | 026-04.b2.d1.d2.d2 short | 150 | 151 | 67 | 67 | 0.6535 | 0.5109 | 0.1427 | 22 |
| up | 030-03.b1.b2.d1 long | 1272 | 1280 | 521 | 340 | 1.072 | 0.6422 | 0.43 | 22 |
| up | 031-01.g1 long | 1721 | 1735 | 257 | 257 | 1.235 | 0.5542 | 0.6812 | 22 |
| up | 031-01.g1.g1.g1.g3 long | 1564 | 1591 | 496 | 313 | 1.307 | 1.127 | 0.1799 | 22 |
| up | 031-01.g1.g1.g1.g3 short | 4 | 4 | 4 | 4 | 0.9452 | 5.214 | -4.268 | 22 |
| up | 031-01.g1.g1.g2.g1.d1 long | 1903 | 1921 | 268 | 268 | 2.052 | 1.46 | 0.5921 | 22 |
| up | 031-01.g1.g1.g2.g1.d1 short | 5 | 5 | 5 | 5 | 7.895 | 2.907 | 4.988 | 22 |
| up | 032-01.b1.b1.e2.d1.d1.d2 long | 1659 | 1668 | 680 | 308 | 7.95 | 7.152 | 0.7974 | 22 |
| up | 032-01.b1.b1.e2.d1.d1.d2 short | 1192 | 1215 | 453 | 220 | 2.165 | 2.522 | -0.3569 | 22 |
| up | 067-02.b1.b1.d3 long | 393 | 396 | 220 | 115 | 10.94 | 7.952 | 2.985 | 22 |
| up | 067-02.b1.b1.d3 short | 130 | 134 | 82 | 54 | 4.897 | 3.197 | 1.7 | 22 |
| up | 074-01.b1.d2 short | 695 | 697 | 222 | 153 | -0.3624 | -0.4063 | 0.04389 | 22 |
| up | 077-01.b1 long | 175 | 184 | 121 | 99 | 0.967 | 0.819 | 0.148 | 22 |
| up | 092-01.e1.e1.e1 long | 1488 | 1491 | 718 | 438 | 1.17 | 1.457 | -0.2875 | 22 |
*tests*
| market | difference | t | n | baseline_n | clusters |
|---|---|---|---|---|---|
| down | 0.2245 | 1.976 | 23122 | 23122 | 1742 |
| up | 0.8297 | 4.839 | 24066 | 24066 | 1937 |
*checks*
- parts_sum_vs_book_daily: 0
- strategy_coins_without_trade_diagnostics: 29
- trades_without_price_bar: 298

## trades_vs_random_kept
*How: the share of that move kept at the exit, by window market up / down, against a random entry, over all years.*

*tables*
*all*
*rows*
| market | member | baseline_trades | trades | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| down | 001-01.a1.c1 long | 3265 | 3284 | 906 | 321 | -0.3305 | -0.1262 | -0.2043 | 20 |
| down | 011-01.b2.b1.d1 long | 818 | 818 | 147 | 147 | 0.01026 | -0.2247 | 0.235 | 20 |
| down | 011-01.b2.b1.d1 short | 628 | 628 | 140 | 140 | 0.2677 | 0.1443 | 0.1234 | 20 |
| down | 011-01.b2.b2.b1.d3.b1 long | 412 | 412 | 85 | 85 | 0.4131 | -0.2587 | 0.6718 | 20 |
| down | 018-05.b1 long | 3293 | 3293 | 679 | 305 | -0.1732 | -0.0865 | -0.08665 | 20 |
| down | 026-03.d3.d1.d1 long | 228 | 228 | 82 | 82 | 0.1523 | -0.1957 | 0.348 | 20 |
| down | 026-03.d3.d1.d1 short | 329 | 329 | 93 | 93 | 0.06769 | 0.03475 | 0.03294 | 20 |
| down | 026-04.b2.d1.d2.d2 short | 271 | 271 | 89 | 89 | 0.4817 | -0.04167 | 0.5233 | 20 |
| down | 030-03.b1.b2.d1 long | 1352 | 1363 | 532 | 338 | 0.2698 | -0.254 | 0.5237 | 20 |
| down | 031-01.g1 long | 1625 | 1632 | 200 | 200 | 0.07433 | -0.3685 | 0.4428 | 20 |
| down | 031-01.g1.g1.g1.g3 long | 1264 | 1268 | 409 | 255 | 0.04333 | -0.1821 | 0.2254 | 20 |
| down | 031-01.g1.g1.g2.g1.d1 long | 1387 | 1394 | 193 | 193 | 0.06221 | -0.2266 | 0.2889 | 20 |
| down | 031-01.g1.g1.g2.g1.d1 short | 4 | 4 | 4 | 4 | -0.3278 | 0.1318 | -0.4596 | 20 |
| down | 032-01.b1.b1.e2.d1.d1.d2 long | 1017 | 1022 | 478 | 231 | -0.3196 | -0.1453 | -0.1742 | 20 |
| down | 032-01.b1.b1.e2.d1.d1.d2 short | 2594 | 2625 | 780 | 307 | 0.06857 | 0.3017 | -0.2332 | 20 |
| down | 067-02.b1.b1.d3 long | 161 | 162 | 117 | 89 | -0.592 | -0.1082 | -0.4838 | 20 |
| down | 067-02.b1.b1.d3 short | 341 | 345 | 205 | 126 | 0.08366 | 0.2546 | -0.171 | 20 |
| down | 074-01.b1.d2 short | 2458 | 2465 | 554 | 348 | 0.09971 | 0.2203 | -0.1206 | 20 |
| down | 077-01.b1 long | 207 | 207 | 112 | 81 | 0.1297 | -0.5768 | 0.7065 | 20 |
| down | 092-01.e1.e1.e1 long | 1468 | 1469 | 628 | 385 | 0.01723 | -0.08956 | 0.1068 | 20 |
| up | 001-01.a1.c1 long | 4519 | 4545 | 1187 | 403 | 0.3747 | 0.4928 | -0.1181 | 22 |
| up | 001-01.a1.c1 short | 8 | 8 | 8 | 8 | -0.05278 | -0.239 | 0.1862 | 22 |
| up | 011-01.b2.b1.d1 long | 699 | 728 | 167 | 167 | 0.4409 | 0.3891 | 0.05182 | 22 |
| up | 011-01.b2.b1.d1 short | 759 | 765 | 172 | 172 | 0.03053 | -0.5736 | 0.6041 | 22 |
| up | 011-01.b2.b2.b1.d3.b1 long | 348 | 356 | 102 | 102 | 0.524 | 0.464 | 0.05994 | 22 |
| up | 018-05.b1 long | 4874 | 4878 | 880 | 376 | 0.3625 | 0.2961 | 0.06636 | 22 |
| up | 026-03.d3.d1.d1 long | 273 | 274 | 77 | 77 | -0.2434 | 0.1221 | -0.3655 | 22 |
| up | 026-03.d3.d1.d1 short | 235 | 241 | 61 | 61 | -0.4553 | -0.07917 | -0.3761 | 22 |
| up | 026-04.b2.d1.d2.d2 short | 150 | 151 | 67 | 67 | -0.3135 | -0.1435 | -0.1699 | 22 |
| up | 030-03.b1.b2.d1 long | 1272 | 1280 | 521 | 340 | 0.3084 | 0.4107 | -0.1024 | 22 |
| up | 031-01.g1 long | 1721 | 1735 | 257 | 257 | 0.4832 | 0.4613 | 0.02193 | 22 |
| up | 031-01.g1.g1.g1.g3 long | 1564 | 1591 | 496 | 313 | 0.2892 | 0.3808 | -0.09159 | 22 |
| up | 031-01.g1.g1.g1.g3 short | 4 | 4 | 4 | 4 | -4.624 | 0.8526 | -5.477 | 22 |
| up | 031-01.g1.g1.g2.g1.d1 long | 1903 | 1921 | 268 | 268 | 0.46 | 0.4124 | 0.04761 | 22 |
| up | 031-01.g1.g1.g2.g1.d1 short | 5 | 5 | 5 | 5 | 0.1013 | -0.9168 | 1.018 | 22 |
| up | 032-01.b1.b1.e2.d1.d1.d2 long | 1659 | 1668 | 680 | 308 | 0.3357 | 0.4001 | -0.06434 | 22 |
| up | 032-01.b1.b1.e2.d1.d1.d2 short | 1192 | 1215 | 453 | 220 | -0.6499 | -0.4535 | -0.1964 | 22 |
| up | 067-02.b1.b1.d3 long | 393 | 396 | 220 | 115 | 0.4418 | 0.4282 | 0.01361 | 22 |
| up | 067-02.b1.b1.d3 short | 130 | 134 | 82 | 54 | 0.1405 | -0.3821 | 0.5226 | 22 |
| up | 074-01.b1.d2 short | 695 | 697 | 222 | 153 | -0.478 | -0.7023 | 0.2244 | 22 |
| up | 077-01.b1 long | 175 | 184 | 121 | 99 | 0.3509 | 0.4386 | -0.08762 | 22 |
| up | 092-01.e1.e1.e1 long | 1488 | 1491 | 718 | 438 | 0.2648 | 0.2581 | 0.006748 | 22 |
*tests*
| market | difference | t | n | baseline_n | clusters |
|---|---|---|---|---|---|
| down | -0.2004 | -1.585 | 23219 | 23122 | 1750 |
| up | 0.4104 | 2.451 | 24267 | 24066 | 1944 |
*checks*
- parts_sum_vs_book_daily: 0
- strategy_coins_without_trade_diagnostics: 29
- trades_without_price_bar: 298

## gap_by_coin_regime_and_side
*A description of the market, not the gap: in each coin's regime at the previous close, by the side the portfolio held (flat, long, short), the portfolio's chained return beside holding the same coins on the same days, over all years.*

*tables*
*all*
*rows*
| coin_regime | side | member | days | episodes | baseline_days | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|---|
| choppy agitated | flat | portfolio | 1278 | 42 | 1278 | -0.01165 | 1.261 | -1.272 | 1 |
| choppy agitated | long | portfolio | 1003 | 120 | 1003 | 0.3072 | 1.277 | -0.9694 | 1 |
| choppy agitated | short | portfolio | 756 | 85 | 756 | 0.011 | -0.4937 | 0.5047 | 1 |
| choppy calm | flat | portfolio | 1876 | 50 | 1876 | 0.00439 | -0.4753 | 0.4797 | 1 |
| choppy calm | long | portfolio | 1634 | 108 | 1634 | 0.5872 | -0.3685 | 0.9557 | 1 |
| choppy calm | short | portfolio | 1213 | 124 | 1213 | 0.06043 | -0.9571 | 1.018 | 1 |
| falling agitated | flat | portfolio | 1160 | 28 | 1160 | -0.002486 | -0.07532 | 0.07284 | 1 |
| falling agitated | long | portfolio | 999 | 72 | 999 | 0.1686 | 0.299 | -0.1304 | 1 |
| falling agitated | short | portfolio | 795 | 94 | 795 | -0.000479 | -0.6 | 0.5996 | 1 |
| falling calm | flat | portfolio | 2141 | 32 | 2141 | -0.03022 | -0.6282 | 0.598 | 1 |
| falling calm | long | portfolio | 1796 | 144 | 1796 | 0.453 | -0.01387 | 0.4668 | 1 |
| falling calm | short | portfolio | 1698 | 129 | 1698 | 0.1626 | -0.4286 | 0.5913 | 1 |
| rising agitated | flat | portfolio | 1926 | 38 | 1926 | 0.02142 | 5.683 | -5.662 | 1 |
| rising agitated | long | portfolio | 1732 | 96 | 1732 | 1.287 | 5.073 | -3.786 | 1 |
| rising agitated | short | portfolio | 1043 | 123 | 1043 | -0.0353 | -0.7301 | 0.6948 | 1 |
| rising calm | flat | portfolio | 1739 | 41 | 1739 | -0.004846 | 35.24 | -35.24 | 1 |
| rising calm | long | portfolio | 1621 | 74 | 1621 | 1.138 | 21.21 | -20.07 | 1 |
| rising calm | short | portfolio | 823 | 118 | 823 | -0.01254 | -0.3863 | 0.3737 | 1 |
| unknown | flat | portfolio | 3580 | 37 | 3580 | -0.007113 | 31.79 | -31.8 | 1 |
| unknown | long | portfolio | 3170 | 158 | 3170 | 1.799 | 59.11 | -57.31 | 1 |
| unknown | short | portfolio | 2337 | 236 | 2337 | 0.1104 | -0.9978 | 1.108 | 1 |
- tests: []
*checks*
- coin_days_without_regime: 16172
- parts_sum_vs_book_daily: 0

## falls_by_box
*Where the falls come from (the gap, common/portfolio_gap.md): the portfolio's points of return by each of its 5 deepest falls (each fall one case), by box (the coin's regime at the previous close and the side held), over all years.*

*tables*
*all*
*rows*
| fall | box | member | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| fall 1 | choppy agitated, flat | portfolio | 57 | 3 | -0.007848 |  |  | 1 |
| fall 1 | choppy agitated, long | portfolio | 35 | 9 | -0.7626 |  |  | 1 |
| fall 1 | choppy agitated, short | portfolio | 48 | 3 | 0.656 |  |  | 1 |
| fall 1 | choppy calm, flat | portfolio | 191 | 5 | -0.2072 |  |  | 1 |
| fall 1 | choppy calm, long | portfolio | 185 | 9 | -6.302 |  |  | 1 |
| fall 1 | choppy calm, short | portfolio | 138 | 9 | 0.3261 |  |  | 1 |
| fall 1 | falling agitated, flat | portfolio | 181 | 4 | 0.1788 |  |  | 1 |
| fall 1 | falling agitated, long | portfolio | 167 | 12 | -0.4333 |  |  | 1 |
| fall 1 | falling agitated, short | portfolio | 145 | 14 | 0.1595 |  |  | 1 |
| fall 1 | falling calm, flat | portfolio | 296 | 4 | -0.8529 |  |  | 1 |
| fall 1 | falling calm, long | portfolio | 278 | 14 | -3.031 |  |  | 1 |
| fall 1 | falling calm, short | portfolio | 242 | 14 | 1.456 |  |  | 1 |
| fall 1 | rising agitated, flat | portfolio | 29 | 3 | -0.00811 |  |  | 1 |
| fall 1 | rising agitated, long | portfolio | 27 | 3 | -0.0784 |  |  | 1 |
| fall 1 | rising agitated, short | portfolio | 9 | 3 | 0.03542 |  |  | 1 |
| fall 1 | rising calm, flat | portfolio | 142 | 6 | -0.1836 |  |  | 1 |
| fall 1 | rising calm, long | portfolio | 137 | 5 | -4.469 |  |  | 1 |
| fall 1 | rising calm, short | portfolio | 83 | 9 | -0.2063 |  |  | 1 |
| fall 1 | unknown, flat | portfolio | 283 | 5 | -0.4194 |  |  | 1 |
| fall 1 | unknown, long | portfolio | 269 | 12 | -4.143 |  |  | 1 |
| fall 1 | unknown, short | portfolio | 244 | 15 | 0.06208 |  |  | 1 |
| fall 2 | choppy calm, flat | portfolio | 4 | 1 | -0.07233 |  |  | 1 |
| fall 2 | choppy calm, long | portfolio | 4 | 1 | -6.044 |  |  | 1 |
| fall 2 | choppy calm, short | portfolio | 2 | 2 | 0.05554 |  |  | 1 |
| fall 2 | falling calm, flat | portfolio | 4 | 1 | -0.07772 |  |  | 1 |
| fall 2 | falling calm, long | portfolio | 4 | 1 | -5.238 |  |  | 1 |
| fall 2 | falling calm, short | portfolio | 4 | 1 | 1.253 |  |  | 1 |
| fall 2 | rising calm, flat | portfolio | 3 | 1 | 0 |  |  | 1 |
| fall 2 | rising calm, long | portfolio | 3 | 1 | -0.05193 |  |  | 1 |
| fall 2 | rising calm, short | portfolio | 3 | 1 | 0.05129 |  |  | 1 |
| fall 2 | unknown, flat | portfolio | 4 | 1 | -0.03904 |  |  | 1 |
| fall 2 | unknown, long | portfolio | 4 | 1 | -3.933 |  |  | 1 |
| fall 2 | unknown, short | portfolio | 2 | 1 | 0.1327 |  |  | 1 |
| fall 3 | choppy calm, flat | portfolio | 7 | 1 | 0.02555 |  |  | 1 |
| fall 3 | choppy calm, long | portfolio | 7 | 1 | -5.227 |  |  | 1 |
| fall 3 | choppy calm, short | portfolio | 2 | 1 | -0.0727 |  |  | 1 |
| fall 3 | rising calm, flat | portfolio | 7 | 1 | -0.7017 |  |  | 1 |
| fall 3 | rising calm, long | portfolio | 7 | 1 | -7.085 |  |  | 1 |
| fall 3 | rising calm, short | portfolio | 2 | 1 | 0.01784 |  |  | 1 |
| fall 3 | unknown, flat | portfolio | 5 | 1 | -0.009367 |  |  | 1 |
| fall 3 | unknown, long | portfolio | 4 | 2 | 0.4483 |  |  | 1 |
| fall 3 | unknown, short | portfolio | 2 | 1 | -0.2723 |  |  | 1 |
| fall 4 | rising calm, flat | portfolio | 6 | 1 | -0.01563 |  |  | 1 |
| fall 4 | rising calm, long | portfolio | 6 | 1 | -6.504 |  |  | 1 |
| fall 4 | rising calm, short | portfolio | 2 | 1 | 0.3995 |  |  | 1 |
| fall 4 | unknown, flat | portfolio | 6 | 1 | -0.4787 |  |  | 1 |
| fall 4 | unknown, long | portfolio | 6 | 1 | -6.429 |  |  | 1 |
| fall 4 | unknown, short | portfolio | 2 | 1 | -0.03699 |  |  | 1 |
| fall 5 | choppy agitated, flat | portfolio | 2 | 1 | -0.03053 |  |  | 1 |
| fall 5 | choppy agitated, long | portfolio | 2 | 1 | -3.239 |  |  | 1 |
| fall 5 | rising agitated, flat | portfolio | 2 | 1 | -0.002627 |  |  | 1 |
| fall 5 | rising agitated, long | portfolio | 2 | 1 | -4.08 |  |  | 1 |
| fall 5 | rising calm, flat | portfolio | 2 | 1 | -0.8451 |  |  | 1 |
| fall 5 | rising calm, long | portfolio | 2 | 1 | -4.517 |  |  | 1 |
| outside | choppy agitated, flat | portfolio | 1219 | 41 | -1.133 |  |  | 1 |
| outside | choppy agitated, long | portfolio | 966 | 113 | 31.58 |  |  | 1 |
| outside | choppy agitated, short | portfolio | 708 | 82 | 0.4941 |  |  | 1 |
| outside | choppy calm, flat | portfolio | 1674 | 49 | 0.695 |  |  | 1 |
| outside | choppy calm, long | portfolio | 1438 | 103 | 65.56 |  |  | 1 |
| outside | choppy calm, short | portfolio | 1071 | 112 | 5.711 |  |  | 1 |
| outside | falling agitated, flat | portfolio | 979 | 24 | -0.4261 |  |  | 1 |
| outside | falling agitated, long | portfolio | 832 | 60 | 16.23 |  |  | 1 |
| outside | falling agitated, short | portfolio | 650 | 80 | -0.1559 |  |  | 1 |
| outside | falling calm, flat | portfolio | 1841 | 31 | -2.134 |  |  | 1 |
| outside | falling calm, long | portfolio | 1514 | 133 | 46.59 |  |  | 1 |
| outside | falling calm, short | portfolio | 1452 | 116 | 12.84 |  |  | 1 |
| outside | rising agitated, flat | portfolio | 1895 | 36 | 2.135 |  |  | 1 |
| outside | rising agitated, long | portfolio | 1703 | 94 | 88.57 |  |  | 1 |
| outside | rising agitated, short | portfolio | 1034 | 120 | -3.513 |  |  | 1 |
| outside | rising calm, flat | portfolio | 1579 | 38 | 1.271 |  |  | 1 |
| outside | rising calm, long | portfolio | 1466 | 72 | 100.5 |  |  | 1 |
| outside | rising calm, short | portfolio | 733 | 107 | -1.494 |  |  | 1 |
| outside | unknown, flat | portfolio | 3282 | 36 | 0.2419 |  |  | 1 |
| outside | unknown, long | portfolio | 2887 | 149 | 119.9 |  |  | 1 |
| outside | unknown, short | portfolio | 2087 | 219 | 10.84 |  |  | 1 |
- tests: []
*falls*
| fall | peak | trough | recovered | depth |
|---|---|---|---|---|
| fall 1 | 2025-07-22 | 2026-05-17 |  | 0.1724 |
| fall 2 | 2022-11-05 | 2022-11-09 | 2023-01-14 | 0.1339 |
| fall 3 | 2017-01-04 | 2017-01-11 | 2017-03-15 | 0.1251 |
| fall 4 | 2016-06-16 | 2016-06-22 | 2016-12-22 | 0.1247 |
| fall 5 | 2017-03-16 | 2017-03-18 | 2017-03-30 | 0.1233 |
*checks*
- coin_days_without_regime: 16172
- parts_sum_vs_book_daily: 0

## loss_days_by_box
*Where the days of loss come from: the portfolio's points of return on its days of loss and of gain, by box (the coin's regime at the previous close and the side held), over all years.*

*tables*
*all*
*rows*
| portfolio_day | box | member | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|---|
| flat day | choppy agitated, flat | portfolio | 1 | 1 | 0 |  |  | 1 |
| flat day | falling agitated, flat | portfolio | 2 | 2 | 0 |  |  | 1 |
| flat day | falling calm, flat | portfolio | 3 | 3 | 0 |  |  | 1 |
| flat day | rising agitated, flat | portfolio | 3 | 3 | 0 |  |  | 1 |
| flat day | rising agitated, long | portfolio | 1 | 1 | 0 |  |  | 1 |
| flat day | rising agitated, short | portfolio | 1 | 1 | 0 |  |  | 1 |
| flat day | rising calm, flat | portfolio | 1 | 1 | 0 |  |  | 1 |
| flat day | unknown, flat | portfolio | 8 | 8 | 0 |  |  | 1 |
| flat day | unknown, long | portfolio | 1 | 1 | 0 |  |  | 1 |
| gain day | choppy agitated, flat | portfolio | 665 | 328 | -0.3032 |  |  | 1 |
| gain day | choppy agitated, long | portfolio | 530 | 274 | 55.74 |  |  | 1 |
| gain day | choppy agitated, short | portfolio | 371 | 209 | 6.475 |  |  | 1 |
| gain day | choppy calm, flat | portfolio | 984 | 479 | 2.53 |  |  | 1 |
| gain day | choppy calm, long | portfolio | 872 | 444 | 184.2 |  |  | 1 |
| gain day | choppy calm, short | portfolio | 606 | 331 | 14.59 |  |  | 1 |
| gain day | falling agitated, flat | portfolio | 599 | 301 | 1.273 |  |  | 1 |
| gain day | falling agitated, long | portfolio | 509 | 265 | 49.23 |  |  | 1 |
| gain day | falling agitated, short | portfolio | 399 | 228 | 5.245 |  |  | 1 |
| gain day | falling calm, flat | portfolio | 1114 | 552 | 0.8723 |  |  | 1 |
| gain day | falling calm, long | portfolio | 930 | 493 | 126.3 |  |  | 1 |
| gain day | falling calm, short | portfolio | 880 | 470 | 34.9 |  |  | 1 |
| gain day | rising agitated, flat | portfolio | 1042 | 496 | 2.687 |  |  | 1 |
| gain day | rising agitated, long | portfolio | 954 | 461 | 201.4 |  |  | 1 |
| gain day | rising agitated, short | portfolio | 535 | 298 | -4.922 |  |  | 1 |
| gain day | rising calm, flat | portfolio | 954 | 445 | 3.228 |  |  | 1 |
| gain day | rising calm, long | portfolio | 902 | 430 | 175.3 |  |  | 1 |
| gain day | rising calm, short | portfolio | 428 | 242 | -2.214 |  |  | 1 |
| gain day | unknown, flat | portfolio | 1888 | 923 | 4.199 |  |  | 1 |
| gain day | unknown, long | portfolio | 1680 | 857 | 301.8 |  |  | 1 |
| gain day | unknown, short | portfolio | 1209 | 668 | 22.42 |  |  | 1 |
| loss day | choppy agitated, flat | portfolio | 612 | 335 | -0.868 |  |  | 1 |
| loss day | choppy agitated, long | portfolio | 473 | 282 | -28.17 |  |  | 1 |
| loss day | choppy agitated, short | portfolio | 385 | 210 | -5.325 |  |  | 1 |
| loss day | choppy calm, flat | portfolio | 892 | 478 | -2.089 |  |  | 1 |
| loss day | choppy calm, long | portfolio | 762 | 434 | -136.2 |  |  | 1 |
| loss day | choppy calm, short | portfolio | 607 | 334 | -8.565 |  |  | 1 |
| loss day | falling agitated, flat | portfolio | 559 | 301 | -1.52 |  |  | 1 |
| loss day | falling agitated, long | portfolio | 490 | 279 | -33.43 |  |  | 1 |
| loss day | falling agitated, short | portfolio | 396 | 218 | -5.241 |  |  | 1 |
| loss day | falling calm, flat | portfolio | 1024 | 548 | -3.937 |  |  | 1 |
| loss day | falling calm, long | portfolio | 866 | 482 | -88.01 |  |  | 1 |
| loss day | falling calm, short | portfolio | 818 | 460 | -19.36 |  |  | 1 |
| loss day | rising agitated, flat | portfolio | 881 | 494 | -0.5623 |  |  | 1 |
| loss day | rising agitated, long | portfolio | 777 | 464 | -117.0 |  |  | 1 |
| loss day | rising agitated, short | portfolio | 507 | 276 | 1.444 |  |  | 1 |
| loss day | rising calm, flat | portfolio | 784 | 447 | -3.703 |  |  | 1 |
| loss day | rising calm, long | portfolio | 719 | 423 | -97.36 |  |  | 1 |
| loss day | rising calm, short | portfolio | 395 | 246 | 0.9827 |  |  | 1 |
| loss day | unknown, flat | portfolio | 1684 | 925 | -4.903 |  |  | 1 |
| loss day | unknown, long | portfolio | 1489 | 855 | -196.0 |  |  | 1 |
| loss day | unknown, short | portfolio | 1128 | 657 | -11.7 |  |  | 1 |
- tests: []
*checks*
- coin_days_without_regime: 16172
- parts_sum_vs_book_daily: 0

## strategies_with_portfolio
*What moves together: each held strategy's daily correlation with the portfolio's return, over all years (read beside falls_by_strategy: its share of the losses in the deepest falls).*

*tables*
*all*
*rows*
| strategy | member | days | episodes | measure | baseline | difference | members |
|---|---|---|---|---|---|---|---|
| 001-01.a1.c1 | 001-01.a1.c1 | 3864 | 32 | 0.8179 |  |  | 1 |
| 011-01.b2.b1.d1 | 011-01.b2.b1.d1 | 3864 | 32 | 0.1824 |  |  | 1 |
| 011-01.b2.b2.b1.d3.b1 | 011-01.b2.b2.b1.d3.b1 | 3864 | 32 | 0.2509 |  |  | 1 |
| 018-05.b1 | 018-05.b1 | 3864 | 32 | 0.7416 |  |  | 1 |
| 026-03.d3.d1.d1 | 026-03.d3.d1.d1 | 3744 | 31 | 0.2841 |  |  | 1 |
| 026-04.b2.d1.d2.d2 | 026-04.b2.d1.d2.d2 | 3864 | 32 | 0.06046 |  |  | 1 |
| 030-03.b1.b2.d1 | 030-03.b1.b2.d1 | 3864 | 32 | 0.3401 |  |  | 1 |
| 031-01.g1 | 031-01.g1 | 3864 | 32 | 0.3901 |  |  | 1 |
| 031-01.g1.g1.g1.g3 | 031-01.g1.g1.g1.g3 | 3864 | 32 | 0.3614 |  |  | 1 |
| 031-01.g1.g1.g2.g1.d1 | 031-01.g1.g1.g2.g1.d1 | 3864 | 32 | 0.5698 |  |  | 1 |
| 032-01.b1.b1.e2.d1.d1.d2 | 032-01.b1.b1.e2.d1.d1.d2 | 3864 | 32 | 0.5772 |  |  | 1 |
| 067-02.b1.b1.d3 | 067-02.b1.b1.d3 | 3864 | 32 | 0.4993 |  |  | 1 |
| 074-01.b1.d2 | 074-01.b1.d2 | 3864 | 32 | 0.1609 |  |  | 1 |
| 077-01.b1 | 077-01.b1 | 3864 | 32 | 0.1628 |  |  | 1 |
| 092-01.e1.e1.e1 | 092-01.e1.e1.e1 | 3864 | 32 | 0.5794 |  |  | 1 |
- tests: []
*checks*
- parts_sum_vs_book_daily: 0
