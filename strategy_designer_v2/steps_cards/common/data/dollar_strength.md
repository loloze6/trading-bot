# The dollar's strength

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c11_markets.py` (this card's), session C's `fred_more.py` (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How much the US dollar buys of the currencies of the main US trading partners, as an index weighted by trade, at each business day: rising when the dollar strengthens. | the Federal Reserve's broad trade-weighted dollar index (goods and services) |
| **Why it could matter** | A strong, rising dollar tightens money worldwide and pulls money out of risky assets priced in dollars, crypto included; a weakening dollar loosens. | (the reasoning; no measure) |
| **Scope** | One value for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **From 2006-01-02** to 2026-12-11 (5,250 days; 215 weekdays without a value: holidays); **the choose years 2016-2021 whole**. | M1 (rule: the weekdays without a value), 2026-12-21 |
| **History source** | **FRED** (series DTWEXBGS, a csv, free, no key; spaced calls). | called 2026-12-18 (C) and 2026-12-21 |
| **Live source** | FRED (the Federal Reserve publishes the index **weekly**, on Mondays, for the week before). | C (2026-12-18); M4 |
| **Frequency** | One value per business day, published once a week. | |
| **Refresh time** | **About a week late:** on 2026-12-21 at 03:00 UTC the newest value was 2026-12-11's. | M4 |
| **Revisions** | **Revised by tiny amounts:** FRED's 2016-2021 values as published on 2022-01-03 against today's: **1,472 of 1,492 days changed**, median 0.002 %, at most 0.05 % (C). Far below a day's move, but a past value read today is not exactly what was known then; the values as known on each date exist in ALFRED's vintages (free). | C's `fred_more.py` (against ALFRED's vintages) |
| **Stand-in** | Not used. | |
| **Quality** | No second source measured (the index is the Federal Reserve's own). | |
| **Why it can't leak** | A business day's value becomes known only when the week's values are published, about a week later; the bot reads day D's value only from that publication. Its history is revised slightly: for an exact past, read the vintage published at each date. | from the refresh time and the revisions above |
