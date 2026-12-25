# Dig 21 `breadth`, part 2: data and cost, facts from public pages
Asked by the study session (2026-12-25, 22:50 Paris). No strategy, no account, no key, no order. Each fact carries its page and the day it was read. Tax and access rules are public facts, not advice.

## Expected, written before any page was opened (2026-12-25)
| Question | Expected |
|---|---|
| 1. Free daily prices with the companies gone | No complete free source. Free sites drop them or keep a few; the complete ones are paid. Published flattering: 1 to 2 % a year on a wide list, more for small companies and for "buy last week's losers"; under 1 % a year on the 500 largest. Lists of index membership by date exist free, so what is missing can be COUNTED, not filled |
| 2. Dates of published results | SEC: free, back to the 1990s, to the second; limits of about 10 requests a second; may refuse without a contact |
| 3. Cost of an order | Spread 1 to 3 bps for a large stock. Minimum fee 0.35 to 2 USD: 14 to 80 bps of 250 USD, 1.4 to 8 bps of 2,500 USD. Currency change 0.2 bps to 25 bps. French tax on trades does not touch US stocks |
| 4. Kraken | Stocks as tokens for the EEA (some tens), perpetual contracts on some of them and on indices; spread 5 to 30 bps, wider when New York is shut |
| Does it kill the dig? | At 540 USD yes (30 bets of 18 USD each); at 10,000 USD not by itself, if fractions are allowed |

## Answer (pages read 2026-12-25, 22:55 to 23:30 Paris)
**At 540 USD question 3 kills the dig. At 10,000 USD it does not kill slow effects, but it removes the breadth: no page read offers many US stocks at once, in fractions, long and short, to a program run from France. Question 1 does not kill it: published effects can be judged on free portfolio series that hold the companies gone.**

### 1. Prices with the companies gone
| Source | Free | Companies gone | From / to | What was seen |
|---|---|---|---|---|
| [Kenneth French's library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | yes, no key | **in: built from CRSP, the academic file** | daily, 1926 to October 2026 | PORTFOLIOS, not single stocks. 104 daily files: 12-month rise, last month's losers, quality (operating profit), industries, by size. Low swing, share issues, accruals: monthly only. No drift after results, no last WEEK's losers. Its page asks for use within its guidelines and may withdraw it |
| [global-q](https://global-q.org/factors.html) | yes | academic factors | daily, 1967 to 2025 | factors and portfolios |
| Yahoo's price page | yes, unofficial | **mostly missing** | | 40 of the 166 stocks that left the index asked, then it refused (429); not pushed further. Bought: 16 of 17 gone. Bankrupt: 2 of 2 gone. Shrunk out of the index: 5 of 17 gone |
| Stooq | | | | did not answer this machine |
| Norgate, Sharadar, CRSP | **paid** (about 630 USD a year quoted on a [forum](https://www.quantconnect.com/forum/discussion/21226/would-you-pay-for-cheap-point-in-time-s-amp-p-500-data-survivorship-bias-free/)) | in | | not opened |

**No free source of single-stock prices holding the companies gone was found.**

**How much it flatters.** No peer-reviewed figure for the 500 largest was found. 1 to 2 % a year is what blogs repeat, without a study. Measured elsewhere: funds, about 1 % a year on long samples ([Carhart and others](https://pages.stern.nyu.edu/~jcarpen0/pdfs/CarhartCarpenterLynchMusto.pdf)); cheap US stocks, 30.1 against 24.6 % a year ([Alpha Architect](https://alphaarchitect.com/dealing-with-delistings-a-critical-aspect-for-stock-selection-research/)); small Indian stocks, 4.9 % a year ([paper](https://arxiv.org/abs/2603.19380)).

**A bound, from [membership by date](https://en.wikipedia.org/wiki/Historical_components_of_the_S%26P_500).** 166 stocks left between 2018-01 and 2026-08: 82 had shrunk, 67 were bought or merged, 8 spin-offs, 4 failed, 5 other (sorted by words in the reason given).
- Using TODAY'S list: all 166 are missing, about 19 a year of 500. That is the large error, and the dated list removes it.
- Using the DATED list with free prices: mainly the bought and the failed are missing, 71, about 8 a year of 500 (1.6 %). The 4 failed, at a loss of 100 %, are 0.09 % a year of an equal book. The bought ones usually end on a rise, so their absence hurts a long book and flatters a short one.
- So the check COUNTS the hole and bounds it for a wide long book. It does not for "last week's losers" or a short side, which pick just those stocks.

### 2. Dates of published results (SEC)
- **Precise to the second.** `data.sec.gov` answered with the name "research-client" and no contact. Apple: 45 results notices (form 8-K, item 2.02) from 2016-01-26 to 2026-11-02, each with its acceptance time (2026-07-30 20:30:28 UTC). Older filings are in a second file, back to 1994-01-26.
- **`www.sec.gov` refused (403)** without a contact, for its index and its rules page. Stopped there; none was given. So: company by company by its number, not the full index by day.
- Limit: 10 requests a second ([SEC announcement](https://www.sec.gov/filergroup/announcements-old/new-rate-control-limits), read through a search, not opened).
- The time is that of the filing. The press release can come before it.

### 3. Cost of one order in a large US stock, one way
| Broker | 250 USD | 2,500 USD | Short side | Fractions | By program |
|---|---|---|---|---|---|
| [Interactive Brokers Ireland](https://www.interactivebrokers.ie/en/pricing/commissions-stocks.php), tiered (minimum 0.35 USD) | 14 bps + 1.4 = **about 15** | 1.4 + 1.4 = **about 3** | yes, [margin account with 2,000 USD or more](https://ibkb.interactivebrokers.com/tag/short-selling?page=1) | yes, [from 1 USD, short too](https://www.interactivebrokers.com/support/faq/articles/83261303) | **whole shares only: "not via API at this time"** |
| Same, fixed price (minimum 1 USD) | about 41 | about 5 | same | same | same |
| [Degiro](https://www.degiro.fr/tarifs): 2 EUR an order, 0.25 % currency change | **over 100** | about 35 | not read | not read | not read |
| Trade Republic (its page did not answer; [review](https://sinvestir.fr/frais-de-trade-republic-2026/)): 1 EUR an order | about 45 + spread | about 5 + spread | not found | yes | not found |
| Kraken, US stocks for Europe | see 4 | see 4 | not found | not found for Europe | not found |

- **Spread:** 2.7 bps on average for S&P 500 stocks ([study](https://www.hec.edu/sites/default/files/documents/overestEspr-v12.pdf), days of 2015), so 1.4 one way. No recent average was found.
- **Under 35 USD an order** the fee is capped at 1 %: 100 bps. The page also says a FRACTION pays "the greater of 1 % of the trade value or USD 0.01"; its examples are orders of 5 USD and less. Read word for word, a fractional order of 250 USD would pay 2.50 USD (100 bps, not 14). Not settled from public pages.
- **Currency** ([page](https://www.interactivebrokers.ie/en/pricing/commissions-spot-currencies.php)): 3 bps if converted automatically; by hand 0.2 bps, minimum 2 USD. Paid once if the account stays in dollars. US fee on sales: 0.2 bps.
- **Borrowing:** the page gives no fixed rate; it changes by stock and day. Not found: a rate for large stocks.
- **What it does to a book**, whole shares, tiered, no borrowing fee:

| Account | Lines | A line | One way | All changed every month | All changed every week |
|---|---|---|---|---|---|
| 540 USD | 30 | 18 USD | 101 bps, and less than one share | 24 % a year | 105 % a year |
| 10,000 USD | 20 | 500 USD | 8.4 bps | 2.0 % a year | 8.7 % a year |
| 10,000 USD | 100 | 100 USD | 36 bps, needs fractions | 8.7 % a year | 38 % a year |

At 540 USD the short side is closed too (2,000 USD asked). A share is often above 500 USD (Meta 627, Microsoft 509 on the broker's own example page), so even 20 lines are crude.

**Tax, public facts, no advice.** The French tax on share purchases is 0.4 % since 2025-04-01 and concerns companies with their seat in France above 1 billion EUR ([BOFiP](https://bofip.impots.gouv.fr/bofip/7575-PGP.html/identifiant=BOI-TCA-FIN-10-30-20250528)); US companies are outside that definition. Gains: 31.4 % flat since 2026-01-01, losses carried 10 years ([impots.gouv.fr](https://www.impots.gouv.fr/particulier/questions/jai-realise-une-plus-value-mobiliere-comment-est-elle-imposee)). An account abroad is declared (form 3916). These were read through a search of the official sites, not page by page.

### 4. Kraken
| Product | What | Cost | Europe | By program |
|---|---|---|---|---|
| US shares, [since August 2026](https://tradeinformer.com/broker-news/kraken-brings-more-than-7000-us-stocks-to-eea-customers-alongside-tokenized-xstocks) | 7,000 and more, [no funds](https://www.kraken.com/learn/how-to-buy-the-sp-500) | no commission; spread and currency "may apply", no figure found | yes, France named | not found; short, fractions: not found |
| Stock tokens (xStocks) | several hundred | [market price + 1 % spread](https://www.kraken.com/legal/xstocks) | yes, after a questionnaire | **no: [order books and API closed to Europe](https://support.kraken.com/articles/xstocks-availability)**, "Convert" only |
| Perpetual contracts | 29 seen (without 3 on companies not yet listed); **28 in [Kraken's list for Europe](https://support.kraken.com/articles/perpetual-contract-specifications-for-clients-in-the-eea)**: 20 companies, 7 funds, 1 index (US100) | [0.05 % to take, 0.02 % to wait](https://support.kraken.com/articles/360048917612-fee-schedule), until 2027-02-10; funding on top; smallest order 0.01 share or less for most | yes, up to 10 times | the bot's own venue; not checked for these contracts |

- **Spread of the contracts, one look on Christmas evening, New York closed:** Nvidia 1.4 bps, Apple 2.9, Tesla 3.1, US100 3.9, SPY 4.1, Google 4.5, Meta 8.9, Amazon 9.1, most others 4 to 16, the gold fund 45. Traded in 24 hours: 0 to 0.9 million USD each. To be read again on a trading day.
- One way at 250 USD: 5 + half the spread, **about 6 to 13 bps**, long or short, no minimum fee: the only route of this page that fits a small account.
- **But 20 companies is not breadth**, half are chips or crypto companies, and the oldest contract is of December 2025: no history to judge on.

## Against what was expected
Right: no complete free prices, paid ones complete, minimum fee fatal at 250 USD, French tax does not reach US stocks, 540 USD killed. **Not expected:** a free daily series of PORTFOLIOS with the companies gone in it; fractions closed to programs at Interactive Brokers; Kraken's tokens closed to programs in Europe; the SEC half open without a contact.

## For part 3, if it goes on
- Judge the 12-month rise, last month's losers and quality on Kenneth French's daily portfolios, large companies apart ("big" halves by size). Costs are not in them: take them from the table above.
- Those files run past 2026-08-31: cut them at that date when reading.

## Not clean, to be known
- **The four final coins.** A first filter on Kraken's public list of contracts was too wide and printed TODAY'S spread and 24-hour volume of ICP, CVX, QNT and MANA (2026-12-25). No past price, no result; used for nothing. The committed script selects by named category.
- **After 2026-08-31.** To see where two of Kenneth French's files end, their last line was printed: portfolio returns of one day, 2026-10-30 (12-month rise, last month's losers). Used for nothing.
- Not found or not opened: Kraken's fee sheet for shares in Europe, a recent average spread, borrowing rates, Trade Republic's own page.

## Second reading, Monday 28 December: Kraken's 28 contracts with New York open (asked by the study session, 2026-12-25)
`tools/contract_costs.py`: each contract's public order book every 10 minutes, 15:30 to 17:30 Paris; the cost of 250 and 2,500 USD at once against the middle of the book, fee apart; and all funding since each opened.
**Expected, written before (2026-12-25):** 250 USD: 1 to 3 bps for the six largest names, SPY and US100, 3 to 8 for the rest. 2,500 USD: at most twice that. Tighter than on Christmas evening for most. Funding: whoever is long pays, 5 to 15 % a year on average, more on the names in fashion: over a month it costs more than the order.
