---
line: 7.g patterns
backtest: 066-02_falling-agitated-fortnight-rise-fades_1d
idea tested: 066-02_falling-agitated-fortnight-rise-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3822 USD
---
## Findings
- **F1:** In falling agitated bars of the explore half, the coins rose more than their normal drift over the next 5 days on the 5-bar grid: +2.25 % drift-adjusted (t 2.03, 72 cases on 34 days). This was positive on all four coins with cases (ATOM +2.95 %, BTC +2.01 %, XMR +2.47 %, ZEC +2.02 %) and in four of five windows (w10 −0.21 % the exception). It runs against any short in this regime.
- **F2:** The swing-scaled 14-day return did not grade the 5-day move that followed (slope −0.10 z per sd, day-clustered t −0.64, 63 cases). Its top quintile was still followed by +2.31 %, against +7.28 % for its bottom quintile and +6.45 % for its fourth, so no monotone fade after large rises shows.
- **F3:** Bars where the forecast was short (active) were followed by about the same drift-adjusted 5-day rise as flat bars: +2.09 % on 41 cases against +2.47 % on 31. The signal picked no worse moment than random to be short.
- **F4:** No other situation graded the next 5 days in this regime. Every one of 13 measures had |t| ≤ 1.0, among them the 5- and 30-day swing-scaled return, the 1-day return, distance below the 14- and 60-day high and above the 14-day low, short-to-long volatility ratio, close location, range size, volume surge, distance to the 50-day mean and the share of up days. The best was distance below the 60-day high at t 1.00, and it pointed toward continuation upward, not down.
- **F5:** The trades lost on every coin before costs: BTC −7.26 % per trade (44 trades, 30 % winners), ZEC −14.20 % (12, 25 %), ATOM −14.00 % (12, 33 %) and XMR −3.17 % (19, 42 %). Fees were small next to these losses: about 0.10 % per trade, against a modelled 0.31 % per round trip. The losses come from the direction, not the cost.
- **F6:** The next-day return by weekday in the regime was positive on Tuesday (+1.72 %, t 2.97, 52 days), Thursday (+1.38 %, t 2.39) and Friday (+0.99 %, t 2.97). No weekday was negative with |t| > 0.4. These cuts come from seven weekdays among many angles, and they point long, so nothing here supports a short.

## Ideas
- No ideas: In falling agitated markets every angle I looked at either graded nothing (13 situation measures, |t| ≤ 1.0, 63 to 72 cases) or pointed to rises: the regime's 5-day moves (+2.25 %, t 2.03), the short signal's own bars and the weekday cuts. So no pattern supports a short position in this box, and the brief's short-side theme reads as not in these data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
