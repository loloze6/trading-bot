# The fear priced in US stock options (VIX)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c11_markets.py` (this card's), session C's `fred_more.py`, `live_and_revision.py`
(2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How large a move of the US stock market (S&P 500) its options price over the next 30 days, in percent a year, at each US trading day's close: high when investors pay up for protection (fear), low when calm. | Cboe's definition of the VIX index (from S&P 500 option prices) |
| **Why it could matter** | A jump in fear on stocks comes with selling of everything risky, crypto included: a market-wide regime of falls; a calm VIX goes with steady risk appetite. | (the reasoning; no measure) |
| **Scope** | One value for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **From 1990-01-02** at the publisher (Cboe); stored from 2015-12-31 to 2026-12-15 (2,789 days; 70 weekdays without a value: market holidays); **the choose years 2016-2021 whole**. | M1 (rule: the weekdays without a value) |
| **History source** | **Cboe's own daily history** (`cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`, free, no key; open, high, low, close) and **FRED** (series VIXCLS, the same closes). | called 2026-12-21 |
| **Live source** | **Cboe's history file** (fresher: on Monday 2026-12-21 at 03:00 UTC it served Friday 2026-12-18's close; FRED stopped at Thursday's). | M4 |
| **Frequency** | One value per US trading day (the close). | |
| **Refresh time** | Cboe: by the next morning (UTC) at the latest; its publication minute not measured. FRED: one to two business days later. | M4; C |
| **Revisions** | **Hardly any:** 0 of 2,789 stored days against a new FRED call (2026-12-21); FRED's 2016-2021 values as published on 2022-01-03 against today's: **1 of 1,511 days changed** (0.54 %) (C). | M2 (rule: differ by more than 1e-9); C |
| **Stand-in** | Not used: the index is the information. | |
| **Quality** | **A second source agrees exactly:** Cboe's own close against FRED's, 2016 to 2026-12-17: **2,790 of 2,790 days equal** (largest gap 0.000). | M3 (rule: agree within 0.005 point; good when 99 % agree) |
| **Why it can't leak** | A day's close is known after the US close (21:15 UTC in winter for the index); the bot reads day D's value only from its publication (Cboe the same night, FRED later), never on D before the close. No revision of note. | from the refresh time and the revisions above |
