# Dollars parked in crypto (stablecoins in circulation)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c20_stablecoins.py` (this card's), session D's `coinmetrics_revisions.py` (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many dollars sit in crypto as dollar-pegged tokens (USDT, USDC and others): money already inside the crypto market, ready to buy coins; its growth is new money arriving, its shrinking money leaving. | the tokens' supply on their chains, in dollars, summed by the source |
| **Why it could matter** | Money arriving in stablecoins is buying power that tends to flow into coins next; a shrinking supply is money leaving the market: a market-wide regime. | (the reasoning; no measure) |
| **Scope** | One value for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **DefiLlama's total: from 2017-11-29** to today, 0 days missing, **but incomplete before 2020** (below). **Coin Metrics' USDT supply from 2014-10-06, USDC from 2018-08-03**. Choose years: 2020-2021 from DefiLlama's total; 2016-2021 from USDT's supply (USDC from 2018). | T2 (rule: the days missing between the first and last day); session D (2026-12-18) |
| **History source** | **DefiLlama** (`stablecoins.llama.fi/stablecoincharts/all`, free, no key; every dollar stablecoin, by chain). **Coin Metrics' free API** (USDT and USDC supply, `SplyCur`; free, no key, non-commercial terms). | read 2026-12-18 (C) and 2026-12-21 |
| **Live source** | DefiLlama (today's row served while the day runs) or Coin Metrics (daily). | |
| **Frequency** | One value per day. | |
| **Refresh time** | DefiLlama's row of a day is served from 00:00 UTC and **updated during the day** (below); the closed day is final after it. Coin Metrics: about 26 hours after the day starts (flash values). | T1; session D (2026-12-18) |
| **Revisions** | **DefiLlama: closed days not revised**: 1 of 3,307 days differs between the copy saved 2026-12-18 and a new call (2026-12-21): **2026-12-18 itself**, the day still forming when it was saved (+0.04 %). Coin Metrics: 1 of 973 values changed in 5 hours (2026-12-18); its values are "flash" (preliminary). | T1 (rule: differ by more than 0.01 %); `coinmetrics_revisions.py` |
| **Stand-in** | Not used. | |
| **Quality** | **DefiLlama's total is incomplete before 2020**: Coin Metrics' USDT + USDC alone is **9,537 times** DefiLlama's total in 2017 (median; DefiLlama's first day counts $110,105), **43 times** in 2018, **2.4 times** in 2019; from 2020 on the two agree in level (USDT + USDC = 0.80 to 0.97 of all stablecoins, the others being the rest). The 30-day changes of the two correlate **0.73** (2019 to 2026). So: before 2020, read USDT's (and USDC's) supply, not DefiLlama's total. | T3 (rule: the median share by year; the correlation of 30-day log changes, 2019 on) |
| **Why it can't leak** | The bot reads a day's supply only after the day has closed (DefiLlama updates the current day while it runs; a closed day does not change). | from the refresh time and the revisions above |
