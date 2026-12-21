# Dates of scheduled US macro announcements (rate decisions, inflation releases)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c15_cpi_release_dates.py` (this card's), session C's FOMC calendar check (2026-12-18).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | The days on which the US central bank announces its rate decision (FOMC meetings) and on which the monthly inflation figure (the consumer price index) is published: the moments when news that moves every market arrives. | the publishers' calendars (the Federal Reserve's; the CPI release dates as recorded by the St. Louis Fed) |
| **Why it could matter** | Markets wait before such announcements (volatility falls, positions shrink) and move on them; risk assets, crypto included, react together. | (the reasoning; no measure) |
| **Scope** | One calendar for the whole market. | |
| **Coin coverage** | All coins (market-wide). | |
| **Time coverage** | **FOMC:** every meeting from 2016 (8 scheduled a year; 2027's already published). **CPI:** every release date from 1949 (ALFRED); 2016 to 2026: 12 or 13 a year (13 when an extra revision date is recorded; 11 in 2025). Choose years whole. | C (2026-12-18); R1 (2026-12-21) |
| **History source** | **FOMC:** the Federal Reserve's calendar pages (`federalreserve.gov/monetarypolicy/fomccalendars.htm`, `fomchistorical<YEAR>.htm`; free). **CPI:** ALFRED's release dates (`alfred.stlouisfed.org/release/downloaddates?rid=10&ff=txt`; free, no key); the publisher's own calendar (BLS) **refused this host (403)**. | read 2026-12-18 (C) and 2026-12-21 |
| **Live source** | The same pages (the year's schedule published ahead). | |
| **Frequency** | FOMC: 8 scheduled meetings a year (plus unscheduled ones); CPI: monthly. | |
| **Refresh time** | **Known ahead:** the FOMC's schedule a year ahead; the CPI's release dates set ahead by the publisher (its calendar not reached). **Unscheduled FOMC meetings are known only when held: 2 of 50 in 2016-2021** (2020-03-02 and 2020-03-15). The hour of each announcement (FOMC 14:00 New York; CPI 08:30 New York, the publishers' usual): **not measured**. | C; R1 |
| **Revisions** | The dates do not change once held. ALFRED's CPI dates against the series' own vintages: **62 of 62 checked agree** (the newest month in each vintage is the one released on the last date before it). | R2 (rule: a vintage's newest month must be the month of the last release date on or before it) |
| **Stand-in** | Not used. | |
| **Quality** | CPI release days fall on weekdays (Monday to Friday) between the 8th and the 24th of the month (2016-2026). | R1 |
| **Why it can't leak** | A scheduled date is known before it comes and may be read in advance; an unscheduled meeting only from the moment it is announced (never before); the result of an announcement (the rate, the inflation figure) only from its publication (see "US inflation as published"). | from the refresh time above |
