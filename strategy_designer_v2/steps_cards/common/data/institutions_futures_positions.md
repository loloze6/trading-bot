# Institutions' positions on regulated bitcoin futures

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c33_cftc.json` (this card's query of the newest reports), session C's CFTC check
(2026-12-18), session D's catalog query (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | How many bitcoin futures contracts are open on the main regulated US exchange (CME), and how the large traders split: speculators (funds) long and short, hedgers, small traders: the positioning of institutions, once a week. | the US regulator's weekly Commitments of Traders report (CFTC), legacy format |
| **Why it could matter** | Funds crowding one side of regulated futures show institutional conviction (or a carry trade); extremes tend to unwind. | (the reasoning; no measure) |
| **Scope** | One value for the whole market (bitcoin; ether's futures from 2021, not measured). | |
| **Coin coverage** | All coins (read as market-wide; it is bitcoin's own). | |
| **Time coverage** | **CME bitcoin from 2018-04-10** to 2026-12-16 (454 weekly reports to 2026-12-14, no week missing, C); Cboe's bitcoin futures 2017-12-19 to 2019-04-30. Choose years 2018-2021. | C; session D (2026-12-18) |
| **History source** | **The CFTC's public reporting API** (`publicreporting.cftc.gov/resource/6dca-aqww.json`, free, no key). | read 2026-12-18 and 2026-12-21 |
| **Live source** | The same API, weekly. | |
| **Frequency** | Weekly (the positions of a Tuesday, normally); **the dates are not always Tuesdays**: the newest three reports served on 2026-12-21 are dated 2026-12-08 (Tuesday), 12-14 (Monday) and 12-16 (Wednesday). | c33 |
| **Refresh time** | A Tuesday's positions are **published the Friday after, 15:30 New York** (the regulator's schedule, C): about 3.5 days after the report's date; for the irregular dates above, the publication date was not measured. | C |
| **Revisions** | **Not measured** (no earlier copy kept). | |
| **Stand-in** | Not used. | |
| **Quality** | Not measured further. | |
| **Why it can't leak** | A report is read from its **publication** (the Friday after its date, 15:30 New York), never from its date (the positions it describes were not public then). | from the refresh time above |
