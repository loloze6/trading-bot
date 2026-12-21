# US inflation as published (the consumer price index as known each day)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c15_cpi_release_dates.py` (this card's).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | The US consumer price level of a month (and so inflation, its change over a year), **as it was published at the time**: the figure the market reacted to, not today's corrected one. | the publisher's index (BLS's CPI for all urban consumers, seasonally adjusted: CPIAUCSL), each month's value as first published |
| **Why it could matter** | Inflation above expectations means tighter money ahead: risk assets fall together; the surprise, not the level, moves the market on the release day. | (the reasoning; no measure) |
| **Scope** | One value for the whole market, per month. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | Decades (ALFRED's vintages of CPI from 1949); choose years whole. | R1 (2026-12-21) |
| **History source** | **ALFRED** (the St. Louis Fed's archive of each series as published on each date; `alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPIAUCSL&vintage_date=<DAY>`; free, no key; plain clients only, spaced calls). | called 2026-12-21 (62 vintages) |
| **Live source** | FRED / ALFRED on the release day; the publisher's own site (BLS) refused this host (403). | |
| **Frequency** | Monthly (12 or 13 release dates a year). | R1 |
| **Refresh time** | Published on the release date (see "Dates of scheduled US macro announcements"), at 08:30 New York (the publisher's usual; **the minute not measured**); FRED shows it the same day. | R1 |
| **Revisions** | **Yes:** the seasonally adjusted index is re-estimated each year: **20 of 22 sampled months** (each January and July 2016-2026) differ today from their first publication, by up to **0.22 %** (2017-01: first 244.158, today 243.618). The first-published value is kept in ALFRED's vintages, so the point-in-time history exists. (The index without seasonal adjustment is normally not revised: not measured.) | R3 (rule: the month's value in the vintage of its release date against today's; revised when they differ by more than 1e-9) |
| **Stand-in** | Not used. | |
| **Quality** | ALFRED's release dates and its vintages agree (62 of 62). | R2 |
| **Why it can't leak** | Read each month's figure **as published on its release date** (its vintage), from that date's 08:30 New York on, never today's revised value and never before its release. | from the refresh time and the revisions above |
