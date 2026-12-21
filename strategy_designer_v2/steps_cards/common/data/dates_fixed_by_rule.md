# Dates fixed by rule (funding settlements, options expiries, halvings)

(A data card, `../data_card.md`. Filled 2026-12-21 by session D; each measure dated, its rule written before it was
measured: `runs/d1221_data_cards/c26_fixed_dates.py`, `c26_listed_expiries.json` (this card's), the funding card's
measures (2026-12-20).)

| Element | What is known | How it was measured |
|---|---|---|
| **Business information** | Moments set in advance by a rule, known to everyone long before they come: the hours when our venue settles funding, the days and hour when the main crypto options and futures expire, the blocks at which bitcoin's new supply is halved. | the rules of the venue (Kraken Futures), of the main options exchange (Deribit), of bitcoin's protocol |
| **Why it could matter** | Traders position before such moments and unwind after: price pinned near large option strikes before an expiry, funding-driven moves around settlement, a halving's supply story. | (the reasoning; no measure) |
| **Scope** | One calendar for the whole market (funding settlements: per contract, the same hours for all). | |
| **Coin coverage** | All coins (the calendar); halvings: BTC (and LTC, BCH by their own rules, not measured). | |
| **Time coverage** | Any date: the rules are known ahead (past and future). | |
| **History source** | The rules themselves, checked on records: **funding settlements**: every hour on our venue (Kraken's funding history has a row each hour, at H:00:00; the funding card). **Expiries**: Deribit's contracts listed today expire at **08:00 UTC**: 8 of 12 dates on Fridays (dailies on other weekdays), **the monthly and quarterly ones on the month's last Friday** (2027-01-29, 02-26, 03-26, 06-25, 09-24); its list of expired contracts returns only the latest one, so past expiries were not checked one by one. **Halvings**: bitcoin's blocks 420,000 at **2016-07-09 16:46 UTC**, 630,000 at **2020-05-11 19:23 UTC**, 840,000 at **2024-04-20 00:09 UTC** (mempool.space, free). | X1, X2 (2026-12-21; rule: every expiry a Friday at 08:00, monthly ones the last Friday; the halving blocks' times) |
| **Live source** | The same rules (the next halving's date is estimated from the block rate: a block height, not a time). | |
| **Frequency** | Funding: hourly; expiries: daily, weekly, monthly, quarterly; halvings: about every 4 years. | |
| **Refresh time** | Known in advance (a contract's expiry when it is listed; a halving's block from the protocol, its minute only when mined). | |
| **Revisions** | None (fixed by rule); a halving's exact time is known only when its block is mined (its block height long before). | |
| **Stand-in** | Not used. | |
| **Quality** | The rule held on every record checked (12 listed expiries; 3 halvings; every funding hour). | X1, X2 |
| **Why it can't leak** | A date fixed by rule is known before it comes; the one exception is a halving's exact minute (a strategy may use its block height, and the day once the block is mined, never its minute in advance). | |
