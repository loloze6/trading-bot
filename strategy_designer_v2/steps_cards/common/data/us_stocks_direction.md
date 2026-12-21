# The direction of US stocks (S&P 500, Nasdaq)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c11_markets.py` (this card's), session C's `fred_more.py` and `live_and_revision.py`
(2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | The level, at each US trading day's close, of the main US stock indexes: the 500 largest US companies (S&P 500) and the technology-heavy Nasdaq composite; their moves say whether investors are buying or selling risk. | the index publishers' closing levels, as republished by FRED |
| **Why it could matter** | When investors sell stocks to cut risk, they sell crypto too: a market-wide fall where every coin drops at once; a rising stock market supports risk appetite. | (the reasoning; no measure) |
| **Scope** | One value for the whole market per index. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **S&P 500: from 2016-12-19** (FRED keeps the last 10 years only), to 2026-12-15 stored (2,511 days; 96 weekdays without a value: US market holidays); **the choose years 2017-2021 whole, 2016 missing**. Nasdaq: from 1971 (C, 2026-12-18); not re-measured today. | M1 (rule: the weekdays without a value between the first and last day); C |
| **History source** | **FRED** (series SP500, NASDAQCOM; a csv, free, no key; it refuses some automated clients and rapid calls: a plain client, spaced calls). No second free source of the S&P 500 reached (Yahoo refused this host: 429; Stooq a JavaScript page). | called 2026-12-17/18 (C) and 2026-12-21 |
| **Live source** | FRED, a business day after the close. | |
| **Frequency** | One value per US trading day (the close). | |
| **Refresh time** | On 2026-12-18 at 01:17 UTC the newest close was 2026-12-16's; on 2026-12-21 at 03:00 UTC (a Monday) 2026-12-17's, Friday's not yet: **one to two US business days late**, the minute not measured. | M4; C |
| **Revisions** | **S&P 500: none found**, 0 of 2,511 stored days against a new call (2026-12-21) and 0 of 2,511 (C, 2026-12-18); its past publications are not kept by FRED (licence: vintages not served), so a revision before 2026-12 cannot be measured. **Nasdaq: revised by tiny amounts**: FRED's 2016-2021 values as published on 2022-01-03 against today's: 617 of 1,512 days changed, median 0.00004 %, at most 0.38 % (C). | M2 (rule: differ by more than 1e-9); C's `fred_more.py` (against ALFRED's vintages) |
| **Stand-in** | Not used: the index levels are the information. | |
| **Quality** | No second source reached for the S&P 500 (above). Nasdaq: not re-measured today (**FRED refused this host, 403, at three spaced calls on 2026-12-21**). | |
| **Why it can't leak** | A day's close is known after the US close (21:00 UTC in winter) and published by FRED one to two business days later; the bot reads day D's close only from its publication, never on D itself. The S&P 500's history is not revised (as far as measurable); the Nasdaq's small revisions are below a day's move but a past value read today is not exactly what was known then: exact values from ALFRED's vintages if needed. | from the refresh time and the revisions above |
