# Network upgrades and forks announced ahead

(A data card, `../data_card.md`. Filled 2026-12-21 by session D from the measures of 2026-12-18, each rule written
before it was measured: session C's `kraken_events.py` (`runs/night_20261218/data_mechanism/`), session D's status-page
reading (`NIGHT_20261218_DATA_SOURCES_RUN.md`, 2i), Ethereum's fork list.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | A change to a coin's own network announced before it happens: an upgrade of its rules, a hard fork (sometimes a split into two coins), a token migration; with the moment the notice was published and the planned time. | our venue's notices to its clients (deposits and withdrawals paused around the event), and the projects' own announcements |
| **Why it could matter** | Traders position before a known upgrade or fork (a "buy the rumour" run, or a split's free coins) and unwind after; a failed or delayed upgrade surprises. | (the reasoning; no measure) |
| **Scope** | Per coin, events (a few in a coin's life). | |
| **Coin coverage** | On our venue's notices: **14 network events on our coins from 2018-11** (BTC 5, ETH 2, FIL 2, BCH 2, ATOM 2, INJ 1); by name from 2016: ETH (2016, 2017, 2019, 2023, 2024, 2025), BCH (2017, 2018, 2020), ATOM (2019, 2026), FIL (2021). Ethereum's own list: every fork since 2015. Other chains: no project-published dated list found. | C's `kraken_events.py`; session D (2026-12-18) |
| **Time coverage** | Our venue's notices from **2016** (the page's history from 2015-09; notices with their announcement minute from 2018-11-14); Ethereum's forks from 2015. Too few events per coin for a per-coin strategy (14 in 8 years). | C; session D |
| **History source** | **Kraken's status page** (`status.kraken.com/history.json` and each event's detail; free, no key); **Ethereum's fork list** (`ethereum.org/ethereum-forks.md`: each fork's block and its announcement link; free). github.com (the projects' own repositories) refused this host (403). | read 2026-12-18 |
| **Live source** | The same page, polled. | |
| **Frequency** | Events. | |
| **Refresh time** | Each notice carries **the minute it was announced** and the planned start (BCH's hard fork: announced 2018-11-14 18:20, planned 2018-11-15 15:40; ETH's Shanghai: 2023-04-05 20:21 for 2023-04-12 21:27). Our venue's notice can come later than the project's own announcement (it is a lower bound of when the event was known). | session D (2026-12-18) |
| **Revisions** | **Rescheduled after the announcement on 69 of 132** of our venue's scheduled events (maintenance and network events together): the planned time read today is often a later revision. | C (rule: more than one "scheduled" update) |
| **Stand-in** | Not used. | |
| **Quality** | Announced before the planned start on 132 of 132 (our venue's scheduled events). | C |
| **Why it can't leak** | An event is read from its announcement minute, with its planned time as it stood at each update, never today's (often revised) planned time, and never before the announcement. | from the refresh time and the revisions above |
