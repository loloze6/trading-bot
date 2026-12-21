# The crowd's mood (an index of fear and greed)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c22_mood.py` (this card's), session C's `live_and_revision.py` (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | A score from 0 (extreme fear) to 100 (extreme greed) summing up the crypto crowd's mood each day, from the market's volatility, momentum and volume, social media, bitcoin's share of the market and search trends. | the publisher's definition (alternative.me's Crypto Fear and Greed Index; its weights are its own) |
| **Why it could matter** | Crowds buy late and sell late: extreme greed comes near tops, extreme fear near bottoms: a contrarian reading of the whole market. | (the reasoning; no measure) |
| **Scope** | One value for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **From 2018-02-01** to today; **4 days missing** (2018-04-14 to 04-16, 2024-10-26). Choose years 2018-2021 (from February 2018). | G1 (rule: the days missing between the first and last day) |
| **History source** | **alternative.me's API** (`api.alternative.me/fng/?limit=0`, free, no key). A second index: CoinMarketCap's (`api.coinmarketcap.com/data-api/v3/fear-greed/chart`, answers without a key; from 2023-06-29 only). | read 2026-12-18 (C) and 2026-12-21 |
| **Live source** | alternative.me, daily. | |
| **Frequency** | One value per day. | |
| **Refresh time** | **Published around 00:00 UTC for the new day**: at 03:16 UTC on 2026-12-21 the day's value was served and the next was announced in 74,598 s (about 00:00 UTC on 12-22); on 2026-12-18 at 01:18 UTC the day's value was not yet out, 78 minutes past due (C). Not at 00:00 sharp. | G3; C |
| **Revisions** | **None found: 0 of 3,237 stored days** differ from a new call (2026-12-21; and 0 of 3,237 on 2026-12-18, C). How the score is computed has changed over the years (its inputs): an old value was computed by the method of its time (not measured). | G2 (rule: the values differ) |
| **Stand-in** | Not used. | |
| **Quality** | **A second index agrees:** CoinMarketCap's against alternative.me's, 1,271 common days (2023-06-29 on): **correlation 0.91**, alternative.me 0.7 point higher on average, the same third (fear, neutral, greed) on 73 % of days. | G4 (rule: the same reading when the correlation is at least 0.8) |
| **Why it can't leak** | A day's value is published around the start of that day (sometimes an hour or more late) and describes the market up to then; the bot reads it one day late (the day after its date), which covers a late publication. No revision found. | from the refresh time and the revisions above |
