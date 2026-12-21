# Our venue's maintenance (deposits, withdrawals or trading of a coin suspended)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D from session C's `kraken_events.py`
(`runs/night_20261218/data_mechanism/`, 2026-12-18), each rule written before it was measured.)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | Our venue's notice that, for a planned period, deposits or withdrawals of a coin (or its trading, or the derivatives platform) will be paused, published before the pause. | Kraken's scheduled maintenance notices |
| **Why it could matter** | While deposits or withdrawals of a coin are paused, prices on our venue can drift from other venues (arbitrage cannot close the gap); a pause of trading is a gap in the bot's own market. | (the reasoning; no measure) |
| **Scope** | Per coin (or the whole venue), events. | |
| **Coin coverage** | **132 scheduled events on our coins from 2018-11-14**: BTC 29, ADA 17, ETH 17, FIL 10, BCH 8, ATOM 8, DOT 7, LTC 7, DOGE 6, XRP 5, AVAX 4, TRX 4, INJ 1, ALGO 1 (final SOL 5, XLM 4, SHIB 1, LINK 1); most about deposits, withdrawals or funding of the coin, not trading. Derivatives platform maintenance: 526 notices from 2019 (session D's count). | C (2026-12-18) |
| **Time coverage** | Notices with their announcement minute from **2018-11-14**; the page's history from 2016. | C |
| **History source** | **Kraken's status page** (`status.kraken.com/history.json`, each event's detail; free, no key). | C |
| **Live source** | The same page (scheduled maintenances), polled. | |
| **Frequency** | Events (weekly platform maintenance; a coin's a few times a year). | |
| **Refresh time** | **Announced before the planned start on 132 of 132**: lead time 10th percentile 2 minutes, **median 10.5 hours**, 90th percentile 117 hours. | C (rule: the announcement minute against the planned start) |
| **Revisions** | **Rescheduled after the announcement on 69 of 132** (more than one "scheduled" update): the planned time read today is often a later one. | C |
| **Stand-in** | Not used. | |
| **Quality** | Not measured further. | |
| **Why it can't leak** | An event is read from its announcement minute, with the planned time as it stood then, never today's planned time. | from the refresh time and the revisions above |
