# US buyers' premium (the coin's price on a US exchange against our venue's)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D from session C's measures of 2026-12-18
(`runs/night_20261218/data_mechanism/coinbase_history.py`, `live_probe/coinbase_probe.py`, record
`NIGHT_20261218_DATA_MECHANISM_RUN.md` (d) series 4), each rule written before it was measured. The five final coins:
dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much more (or less) a coin costs on a large US exchange than on our venue at the same moment, as a share of the price: positive when US buyers pay more. | the gap between two closing prices of the same coin in dollars, at the same minute (00:00 UTC for daily bars) |
| **Why it could matter** | US buyers (institutions, funds, US retail) push the price up first on their own exchange; a growing premium shows their demand before it spreads to other venues; a discount shows them selling. | (the reasoning; no measure) |
| **Scope** | One value per coin and per bar. | |
| **Coin coverage** | **23 of 24** (TRX is not listed on the US exchange). | C (2026-12-18) |
| **Time coverage** | The US exchange's daily candles: BTC 2015-07-20, ETH 2016-05, LTC 2016-08, BCH 2017-12, XRP 2019-02, XLM 2019-03, LINK 2019-06, ALGO 2019-08, ATOM 2020-01, UNI 2020-09, FIL, AAVE, GRT 2020-12, ADA, CRV 2021-03, DOGE, DOT, SOL 2021-06, SHIB 2021-09, AVAX 2021-09, NEAR, INJ 2022-09, LDO 2022-11; **0 days missing** on every coin. The premium itself needs both venues: from the later of the two first days. | C (rule: the days missing between the first and last candle) |
| **History source** | **Coinbase Exchange's public candles** (`api.exchange.coinbase.com/products/<COIN>-USD/candles`, free, no key); our venue's own closes. | C (2026-12-18) |
| **Live source** | The same candles (hourly or daily), or its public trades (at once). | C's probe |
| **Frequency** | Any bar size (candles of 1 minute to 1 day). | |
| **Refresh time** | The hourly candle of 00:00 to 01:00 was first served at **01:04:53**, and its close and volume were final only then (the endpoint refreshes about every 5 minutes): **about 5 minutes after the hour**. From the trades endpoint: at once (not probed). | C's `coinbase_probe.py` (2026-12-18, polls every 10 s from 00:59 to 01:06) |
| **Revisions** | Two fetches of the same past month gave the same closes on 31 of 31 days. | C (rule: equal closes) |
| **Stand-in** | Not used: the US exchange's own prices are the information. | |
| **Quality** | Against our venue's closes, the rule fixed before (usable when the median gap is below 0.5 % and fewer than 1 % of days are beyond 2 %): **usable on 14 of 18** non-final coins checked; BTC, ETH, LTC fail on 2015-2017's large gaps (1.2 % to 2.3 % of days beyond 2 %), INJ on 1.3 % of days. **Median gap 0.075 %** (by coin 0.03 % for XRP to 0.13 % for CRV), smaller each year (AAVE 0.36 % in 2020, 0.05 % in 2026): mostly below the cost of a round trip, so only its large moves can matter. | C's `coinbase_history.py` |
| **Why it can't leak** | An hourly close is final about 5 minutes after the hour on the candles: the bot reads the US close of hour H no earlier than H + 1 h 05 min (the next hourly bar), or reads the trades themselves at once. A daily close: after 00:05 UTC. | from the refresh time above |
