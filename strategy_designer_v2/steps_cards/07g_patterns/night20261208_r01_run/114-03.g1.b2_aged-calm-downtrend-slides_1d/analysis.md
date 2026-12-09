---
line: 7.g patterns
backtest: 114-03.g1.b2_aged-calm-downtrend-slides_1d
idea tested: 114-03.g1.b2_aged-calm-downtrend-slides
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3877 USD
---
## Findings
- **F1:** In a choppy market (trend only), the coin's past 20-day return carries into its next 10-day excess return. The OLS slope is +0.104 with t 2.74 on 155 non-overlapping cases; on the 10-day return it is +0.152, t 2.25. This is the strongest pattern of about 40 cuts, so it is only modestly above what chance could give.
- **F2:** In choppy bars the decline side carries the effect. The two lowest quintiles of the 20-day return scaled by its 20-day swing gave -4.9 % (t -2.04, day-clustered t -1.26, 21 days) and -4.4 % (t -1.98, day t -1.49, 19 days) excess over 10 days. The three upper quintiles gave +0.3 %, +1.3 % and +1.2 %, none with |t| above 0.7.
- **F3:** Choppy cases in the lowest 20-day-return third were negative in 3 of the 4 years seen: 2019 -9.5 % (t_day -3.47, 6 days), 2020 -5.1 % (5 days), 2021 -3.9 % (9 days), against 2018 +2.0 % (6 days). They were negative on 5 of 6 coins (BCH -7.9 % t_day -2.10, ZEC -5.9 %, LTC -5.6 %, BTC -2.4 %, XMR -1.1 %; ADA +0.1 % on 3 cases).
- **F4:** The falling-calm cases of the tested idea vary widely by window, from w13 +18.8 % (t 4.53, 11 cases) and w10 +5.6 % to w9 -7.4 % (t -2.52, 34 cases) and w12 -5.6 % (t -3.35, 34 cases). The idea's null slope (t 0.50, 615 cases) therefore mixes a few windows that point opposite ways rather than showing a steady effect of the state's age.
- **F5:** For falling calm states that began inside a window, the 10-day excess return was +0.6 % at ages up to 20 days (27 cases, 18 days) and -7.2 % at ages 41 to 80 days (t_day -2.81, 16 cases, 11 days). This points the tested idea's way, but the day-clustered test on all cases did not confirm it, so it adds no new idea.
- **F6:** Falling agitated cases had a positive 10-day excess return of +3.3 % (t 1.67, 59 cases), and +11.5 % at state ages 21 to 40 days (t_day 2.76, 6 days). This is the rebound the map already holds in falling agitated long (5 strategies), so it is not a discovery.
- **F7:** The book's total move per case was -1.34 % against a 0.30 % trade cost, but its unusual move was -0.19 % (t -0.15). Its short paid only from the coin's normal fall, with no timing gain, and its daily mean was negative in 7 of the 10 windows where it traded.

## Ideas
- `114-03.g1.b2.g1_choppy-slide-keeps-sliding` (from F1, F2, F3): In a choppy market, the larger the coin's fall over the past 20 days relative to its 20-day swing, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
