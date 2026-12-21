# Korean buyers' premium (crypto's price in Korea against the world's)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D from session C's `upbit_premium.py`
(`runs/night_20261218/data_mechanism/`, 2026-12-18), each rule written before it was measured. The five final coins:
dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much more (or less) coins cost on Korea's largest exchange, in won converted to dollars, than on our venue: the demand of Korean retail buyers, kept apart from the world's by capital controls. | a coin's daily close in won (Upbit) times the won's dollar rate (FRED), against our venue's close |
| **Why it could matter** | A high premium is Korean retail euphoria (in 2017-2018 and 2021 it marked tops); a discount is Korean selling. | (the reasoning; no measure) |
| **Scope** | **One value for the whole market**: the premium's median by year is nearly the same on every coin (2017: 2.5 % to 3.2 %; 2020: -0.4 % to -0.6 %; 2021: 3.2 % to 3.4 %; 2024: 2.2 %; 2026: 0.3 %): it is the won market's premium, not a coin's. | C (2026-12-18) |
| **Coin coverage** | Read on BTC, ETH, XRP, BCH (the longest); 17 of 19 non-final coins are listed in won (not LDO, LTC). | C |
| **Time coverage** | **BTC, ETH, XRP, BCH from 2017-09-25**, ADA 2017-10, TRX 2018-04, ATOM 2019-05, DOT 2020-10, most others 2021-2022, CRV 2026-08; 0 to 3 days missing; 0 days without a trade. Choose years: 2017-2021 (from late September 2017). | C (rule: the days missing between the first and last day) |
| **History source** | **Upbit's public API** (`api.upbit.com/v1/candles/days`, free, no key; days from 00:00 UTC) and **FRED's won rate** (DEXKOUS, free). | C |
| **Live source** | Upbit, at once (today's candle forming from 00:00 UTC); the won rate from FRED, a day or more late (an intraday rate: not measured). | C |
| **Frequency** | Daily (Upbit's candles exist down to minutes; the won rate is daily). | |
| **Refresh time** | Upbit's day closes at 00:00 UTC; FRED's won rate one or more business days late (as its other series): the premium of day D is complete when D's won rate is published. Not probed. | C |
| **Revisions** | Not measured. | |
| **Stand-in** | Not used. | |
| **Quality** | 35 to 37 days beyond 20 % on BTC, ETH, XRP, BCH, all in the 2017-2018 boom (the premium was real then, the "kimchi premium"). | C |
| **Why it can't leak** | Day D's premium is read only once both its Upbit close (00:00 UTC of D + 1) and its won rate (FRED, D + 1 or later) are published. | from the refresh time above |
