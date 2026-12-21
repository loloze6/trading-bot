# Value locked in a chain's applications

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c21_tvl.json` (this card's query: which chains and days are served, rule: the first
and last day, the days missing between them), the map (2026-12-17). The five final coins: dates and counts only.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many dollars users have deposited in the applications (lending, exchanges, staking) built on a coin's chain: how much the chain is used as a financial platform. | the source's sum over the applications it tracks on each chain, in dollars |
| **Why it could matter** | Money flowing into a chain's applications is demand for its coin (fees, collateral); money leaving is the opposite; a platform coin's price can follow its chain's use. | (the reasoning; no measure) |
| **Scope** | One value per chain (so per platform coin), per day. | |
| **Coin coverage** | **14 of 24** coins have a chain counted (ETH, AVAX, FIL, BTC, LTC, DOGE, XRP, TRX, ATOM, BCH, NEAR, ALGO, ADA, INJ; final SOL, XLM); not AAVE, CRV, GRT, LDO (applications, not chains), DOT, and final UNI, LINK, SHIB. For coins whose chain hosts little (BTC, LTC, DOGE, BCH, XRP), the value measures a side business, not the coin. | c21 query (2026-12-21) |
| **Time coverage** | ETH from 2017-09-27, TRX 2020-04, AVAX 2021-02, BTC 2021-03, ALGO 2021-06, NEAR 2021-08, ATOM 2021-11, ADA 2022-01, LTC, DOGE, BCH 2022-05, FIL 2022-07, INJ 2022-11, XRP 2024-03 (final SOL 2021-03, XLM 2024-02), to today; 0 days missing except BCH (71). Choose years 2016-2021: ETH from late 2017, TRX from 2020; the others 2021 or later. | c21 query |
| **History source** | **DefiLlama** (`api.llama.fi/v2/historicalChainTvl/<chain>`, free, no key). | read 2026-12-21 |
| **Live source** | DefiLlama, daily. | |
| **Frequency** | One value per day. | |
| **Refresh time** | Not measured. | |
| **Revisions** | **Recomputed history** (the map, 2026-12-17: when the source fixes or adds an application's counting, it recomputes that application's past); **not measured by us** (no earlier copy kept). | the map |
| **Stand-in** | Not used. | |
| **Quality** | No second source measured. | |
| **Why it can't leak** | The bot would read a closed day only. **But the history is recomputed when counting is fixed**: as served, it may hold knowledge nobody had then; **not point in time**: not usable for choosing a strategy unless each day's value is recorded as fetched, from now on. | from the revisions above |
