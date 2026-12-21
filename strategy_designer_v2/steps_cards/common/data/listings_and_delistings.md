# Listings and delistings of a coin on exchanges (announced ahead)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D from the measures of 2026-12-18, each rule written
before it was measured: session C's `binance_events.py` (`runs/night_20261218/data_mechanism/`), session D's
announcement sample and Kraken, KuCoin, OKX probes (`NIGHT_20261218_DATA_SOURCES_RUN.md`, stage 3 item 5 and 2i).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | An exchange's public notice that a coin will start trading there (a listing: a new spot pair, a new futures contract) or stop (a delisting), with the moment the notice was published, which comes before the event itself. | the exchanges' own announcements |
| **Why it could matter** | A listing on a large exchange opens the coin to new buyers: the price often runs up on the notice and fades after; a delisting forces holders out. | (the reasoning; no measure) |
| **Scope** | Per coin, events (a few in a coin's life). | |
| **Coin coverage** | **Binance's notices name all of our coins**: 125 events on the 24 live coins (26 spot listings, 47 futures contracts, 2 delistings, 50 others: margin, new pairs, earn). | C (2026-12-18; a coin's ticker as a whole word in a title) |
| **Time coverage** | **Binance from 2017-09-28** (its catalogue's oldest title read); events per coin in the choose years 2016-2021: **median 4** (0 for LDO, 9 for DOT). KuCoin from about 2019 (843 listing notices). OKX from 2025-06 only. Kraken: spot listing posts on its blog (418), dated to the day only; futures delistings on one support page (upcoming ones about a month ahead; past notices' dates not kept); futures listings not announced one by one (only each contract's opening date). | C; session D (2026-12-18) |
| **History source** | **Binance's announcement catalogues** (`www.binance.com/bapi/composite/v1/public/cms/article/catalog/list/query?catalogId=48` listings, `161` delistings; the detail call gives `publishDate`; free, no key; Binance's API host refuses this host, its website host answers). **KuCoin's** (`www.kucoin.com/_api/cms/articles?category=listing`). Kraken's blog sitemap, its support centre, its instrument list. | read 2026-12-18 |
| **Live source** | The same catalogues, polled. | |
| **Frequency** | Events (Binance: about 2,800 notices of all coins since 2017). | |
| **Refresh time** | Each notice carries its **publication minute** (Binance: `publishDate`, milliseconds UTC). **Lead time before trading**, Binance listings of 13 of our coins: **0 to 25 hours** (XRP -0.9 h: the 2017 "Binance Lists X" notices came as trading opened; ALGO 21.4, CRV 25.5); a futures delisting: **7 days** ahead (CRV, 2022-06); Kraken's futures delistings: **about a month** ahead (notice 2026-11-30 for 2026-12-30). | session D (2026-12-18; rule: the notice's minute against the coin's first hourly bar on Binance) |
| **Revisions** | A notice's `publishDate` is its first publication; `lastUpdateTime` was empty on the 18 sampled (no later edit recorded). Not measured further. | session D (2026-12-18) |
| **Stand-in** | Not used (each exchange's notices are its own events). | |
| **Quality** | A notice names a coin by its ticker in its title: a ticker inside another word or a renamed coin can be missed or confused (not measured). | |
| **Why it can't leak** | An event is read from its notice's publication minute, never from the trading start it announces (that would read a notice before it existed). Kraken's past futures delistings have no notice date: usable only from now on, recording each notice when seen. | from the refresh time above |
