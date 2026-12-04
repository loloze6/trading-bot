---
line: 7.b inconclusive
backtest: 107-02_shadow-share-of-range-rise_1d
idea tested: 107-02_shadow-share-of-range-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2243 USD
---
## Findings
- **F1:** Step 5's result is on the side the idea predicts but just short of the bar: the slope t of the 3-day excess return on the forecast is 1.97 against a confirm threshold of 2, with the top third beating the bottom third by +1.06 % over 1,095 grid cases. In the half shown here the same regression gives t 0.38 on 340 cases at 3 days, so the evidence is thin rather than contrary.
- **F2:** The effect is spread over few cases and is uneven by coin: at 3 days, LTC carries most of the cases and the only positive slope (173 cases, t 1.39), while XMR (63, t −0.89), XRP (44, t −0.87) and ZEC (60, t −0.16) are small and slightly negative. ADA has too few regime bars to count.
- **F3:** The effect is uneven by period: the slope is positive in 2018 (26 cases, t 2.67) and 2017 (61, t 0.41) but negative in 2021 (166 cases, t −0.99). The 3-day mean excess return swings across windows from −6.6 % (w17) to +3.5 % (w5), so the market's own moves drown a per-case effect of this size.
- **F4:** The response across the forecast's fifths is not graded. Mean 3-day excess is +0.9 %, +0.2 %, +0.6 %, −2.9 % and +2.6 % from the lowest to the highest fifth, so only the very strongest shadows separate from the rest.
- **F5:** The idea's size per case is indistinguishable from zero and below a trade's cost. The unusual move is −0.49 % (t −0.95, 602 days) and the total move −0.03 %, against a cost of 0.31 % per trade, so even a confirmed slope would not by itself make the book pay.
- **F6:** The idea is best read at its own horizon. The raw shadow share gives t 1.10 at 3 days against 0.09 at 1 day, 0.29 at 5 days and −0.14 at 10 days, and the shadow measured against the coin's usual swing (the brief's own wording) gives t 2.27 at 3 days. That swing-relative measure's top fifth earns +3.6 % excess against −1.3 % to +2.0 % for the other fifths.
- **F7:** More data is available than the test used. Only 5 of the 12 named coins ran here, and ALGO, CRV and GRT are not in the workflow's data, while BTC, ETH, LINK, UNI, SOL, AVAX, NEAR, SUI, TAO and ONDO have daily data the test did not use. Each adds cases in its own rising agitated periods, which is what a slope t of 1.97 lacks.

## Ideas
- `107-02.b1_shadow-share-more-coins` (from F1, F2, F7): In a rising, agitated market, the larger the share of a day's high-to-low range that its lower shadow fills (a deep low with the close back near the day's high), the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
