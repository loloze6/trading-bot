# Direction 6: dated events (started 2026-12-24 00:00 Paris)

Question: does the price move in a predictable way around events known in advance, or published at a known second, and does it pay after costs?

## Rules, written before any price was read (2026-12-24, 00:30 Paris)
**When an event counts.** A notice: the millisecond of its `publishDate`. A coin's opening on another exchange: the minute of its first trade there (what was announced before it is not used).
A scheduled date (central bank, inflation, jobs, options expiry): known a year ahead; its result, only from its hour on.

**Prices.** Binance spot, public archive, removed pairs included (`fetch_bars.py`, 15 minutes; one-minute bars around each event). A coin with no USDT pair: its BTC pair times BTC. The first 24 hours after a coin's own opening are left out, except where the event is that opening.
**Entry.** "One minute after": the opening price of the first minute that starts at least 60 seconds after the event. "One hour after": the same, 60 minutes later (this is the "one bar late" of the bar).
**Costs.** 9.5 bps each way; beside it 20 bps each way, since most of these coins are thinner than ours.
**Measure for each kind:** number of cases, by year; the move in the 24 h and 1 h before; in the first minute; then 1, 4, 24, 72 h from each entry; the same less BTC's move (what is the event's, not the market's); the share right; and a comparison with the same coins at random dates (7 to 60 days away, 20 draws a case).
**t.** Cases of one day are averaged first, so that ten coins in one notice count once.
**Under 20 cases: said so, not judged.**
**Judge.** The kinds whose main bet reaches t 2 in the event table go to `fast.py` (`panel_from`, all coins of the kind) for the bar of the brief.

**The main bet of each kind, its way written before.** One each: these are the variants.
| # | Kind | Bet | Why |
|---|---|---|---|
| 1 | Binance will list a coin already traded elsewhere: the notice | long 4 h | new buyers, not all there in the first minute |
| 2 | that coin once open on Binance | short from 1 h after the opening, 72 h | the buyers of the news have bought; early holders sell |
| 3 | Binance futures contract on a coin already on its spot: the notice | long 4 h | attention |
| 4 | the same contract | short from 24 h after the notice, 72 h | selling short becomes possible |
| 5 | margin or isolated margin opened on a coin | long 4 h | buying with borrowed money becomes possible |
| 6 | Binance will delist a coin: the notice | short 24 h | holders must leave |
| 7 | a sale or farming of a new coin paid in BNB (Launchpad, Launchpool): the notice | long BNB 24 h | BNB must be held to take part |
| 8 | Binance will support a coin's upgrade, fork, swap or airdrop: the notice | long 72 h | "buy the rumour"; holding gives the right |
| 9 | opening on Coinbase of a coin already on Binance | short from 1 h after, 72 h | the run came before |
| 10 | opening on Upbit (won) of a coin already on Binance | short from 1 h after, 24 h | Korean rush, then return |
| 11 | central bank's scheduled decision | long the 24 h before, out 15 minutes before | the drift known on stocks |
| 12 | the same, after | follow the first hour's move, 24 h | news is digested slowly |
| 13 | US inflation | long the 24 h before | as 11 |
| 14 | US inflation, after | follow the first hour, 24 h | as 12 |
| 15 | US jobs | long the 24 h before | as 11 |
| 16 | US jobs, after | follow the first hour, 24 h | as 12 |
| 17 | monthly options expiry (last Friday, 08:00 UTC) | short the 24 h before | price held down until then |
| 18 | the same, after | long 24 h | released |
| 19 | weekly expiry | short the 24 h before | as 17 |
| 20 | weekly expiry, after | long 24 h | as 18 |

The scheduled dates (11 to 20) are measured on the 25 research coins together, equal money, those open on the day.
**20 variants: bar t 2.9.** Everything else in the tables (other lengths, the opposite way, the other entry) is shown to understand. If one of those cells is taken up, all the cells count: about 20 kinds x 4 lengths x 2 entries x 2 ways = 320, bar t 3.9.

**Known in advance to be weak:** a market that rose most of 2020 and 2021 pays every long (hence the measure less BTC and the random dates); shorting these coins was often impossible to 2021; Kraken Futures lists some 300 coins today, not each of these.

## Second rule, written after the first tables, before its own result (2026-12-24, about 00:50 Paris): could it be sold short?
The first tables sell coins short at spot prices, as if anyone could. Most could not be sold short. So the short bets 2, 4, 6, 10 are made again **only on coins whose dollar perpetual was already
trading on Binance at the time of entry (for one hour at least), at the perpetual's own prices, with the funding it paid** (Binance futures archive). Same entry, same length, same costs.
This version is the one that counts for money; the spot version only says whether the effect exists. 4 more variants (24 in all, bar t 2.9 for up to 30). Under 20 cases: said, not judged.
