# Information: the catalogue of what a strategy can read (notion E)

(A code-only function of the reasoning layer, `../README.md`; definition `../../common/information.md`. Its card keeps
the step card's spine and replaces what only a model step needs (prompt, model variants) with its rules, as
`../../orchestration/README.md` says. **Status: built 2026-12-10 (the night of topic 72), validated on the disk:
`validation/reading.md`.**)

## 1. Business objective, one question
**What can a strategy read today, on which coins and from when, and what history would a missing kind need?**
Why: on 2026-12-09 the next aspect was other information (funding, open positions, forced sales, other coins), and
nothing said what exists; a hypothesis needing it could only stop (`../../common/information.md`).

## 2. Input
Only what is on disk, read only:
- the data folder the backtest reads: `trading-bot/local_data/` (`trading-bot/data/data_manager.py:1502`, the engine's
  loader; `../../common/data_available.md` names its `kraken_*` files), scanned whole, subfolders included;
- the column table of `../../common/data_available.md` ("The information the data provides"), and this card's table
  below for the columns it does not class yet;
- `../../common/idea_category_components.csv` (which components read which kind);
- the workflow's venue (`04_backtest/helper/run_backtest.py`, `VENUE`) and what that venue drops
  (`trading-bot/backtest/venue_resolver.py`, `resolve`, called read only), both through `../../common/target_box.py`
  (`workflow_venue`; also `available_information` and `feed_files`: one definition with the steps);
- `../../common/data_use.md`'s choose part (2016-01-01 to 2021-12-31), for the information requests;
- `../../common/information.md`'s table "What the live bot reads" (the `live` field).

## 3. Output
`catalogue.json` (the rows) and `catalogue.md` (the same, as tables), in this folder. Small, committed, rebuilt by:
```
VENV_PYTHON strategy_designer_v2/steps_cards/reasoning/information/helper/catalogue.py [--data DIR] [--out DIR]
```
(`--data` and `--out` only for the tests; by default the bot's `local_data/` and this folder.)

## 4. What a catalogue row is
**One row says, for one kind of information and one coin, whether its history is on disk, from when to when, at
which bar, in which file, whether the workflow's backtest would hand it to a strategy, and which components turn it
into a forecast.** A kind not on disk for a coin carries its information request: the history the choose part needs.
One more row says whether a strategy can read **other assets at the same time** (question 3), derived from the information provided (rule 6).

## 5. The fields of a row
| Field | What it is for / who uses it / what goes wrong without it |
|---|---|
| `kind` | one of the 8 kinds of `idea_category.md`, question 1 / the operator (no step of today's chain reads the catalogue) / a hypothesis cannot say what it lacks |
| `coin` | the coin (the file's symbol without its quote, `USD` or `USDT`); `all` for a feed with no coin / the same / a request cannot name its coins |
| `available` | yes when a file of that kind holds a value for the coin / the same / a test is planned on data that is not there |
| `from`, `to` | the first and last day with a value, over the kind's files / the operator (does it cover the choose part?) / a test is run on a history too short |
| `bar` | the bars of the kind's files (`1d`, `4h`, `1h`, `8h`) / the same / a plan on a bar with no file |
| `source` | the files, each with its venue, bar, from, to / the auditor / a row cannot be checked against the disk |
| `read_by_the_workflow` | yes when one of its files is on the workflow's venue, or is a feed file the engine reads on that venue (`target_box.feed_files`), and its feed is not dropped there; else no, with the line that says why / the operator / a hypothesis is tested on data the engine never hands to a strategy |
| `live` | what the live bot fetches of the kind today: source, bar, how long after the bar's close it is known; `no` for a kind not in `information.md`'s table / the operator / a hypothesis is tested on information that can never be traded |
| `readable` | the components of `idea_category_components.csv` that read the kind (count here, names in the json's `components`) / the operator / a kind looks usable when no component reads it |
| `request` | for a kind not available (or not read by the workflow): the history needed, from `max(2016-01-01, the coin's first price day)` to its last price day, the choose part being 2016-2021 / the operator (an information request, `information.md`) / a request asks for less than the choose part |

## 6. The rules (one rule each, never a case)
1. **The files:** every `.csv` under the data folder, subfolders included. Any other file is listed as not data.
2. **A file's coin and venue, from its name** (the engine's naming: `ccxt_fetcher.py` and `funding_rate_fetcher.py`
   `cache_key`, Binance un-prefixed, any other exchange prefixed): `<exchange>_<SYMBOL>_<rest>` or `<SYMBOL>_<rest>`
   (Binance). The coin is the symbol without its quote (`USDT`, then `USD`). A file whose first part is a feed name of
   the engine (`fear_greed`) has no coin: `all`, no venue. The bar is the name's last part (`1d`, `4h`, `1h`, `8h`, `daily`).
3. **A file's kinds, from its columns:** each column holding at least one value (not empty, not always 0) is classed by
   `data_available.md`'s table, then by the table below; a column neither classes is listed as `unclassed`, never guessed.
4. **A file's feed, from its name** (the engine's cache keys): `funding_rate` when the name holds `funding`,
   `fear_greed` when it holds `fear_greed`, else the price bars. **Read by the workflow** when the file's venue is the workflow's (`run_backtest.py`, `VENUE`;
   a feed with no venue matches any), or the file is one the engine reads for a feed on that venue (`target_box.feed_files`,
   e.g. `krakenfutures_<SYMBOL>_funding_1h.csv` on Kraken), and its feed is not in that venue's `drop_feeds` (`venue_resolver.resolve`).
5. **Readable:** a component reads a kind when its `information` or `information_by_setting` names it.
6. **Other assets at the same time** (since 2026-12-17, as the steps derive it): yes when "macro and other markets" is
   among the information provided (`target_box.available_information`: what a strategy is handed); no otherwise. The row
   quotes no line (`lines: []`). On 2026-12-21 it is yes (the other coins of the run's list, sp500, vix). The committed
   `catalogue.json` (built 2026-12-17 01:27) predates this rule and still says no (Open 4).
7. **Coins:** every coin with a file. A kind with no file for a coin gives a row `available: no` with its request.
   "macro and other markets" is the "other assets" row (on disk: the other coins' files, and `fred_SP500_1d.csv`,
   `fred_VIXCLS_1d.csv` and the US yields).

**The columns `data_available.md` does not class yet** (the auxiliary feeds' columns; proposed for its table, "Open"):
| Column | Information | Why |
|---|---|---|
| funding_rate | derivatives | the perpetual's funding rate (the funding feed's column, `funding_rate_fetcher.py`) |
| mark_price | derivatives | the perpetual's mark price |
| fear_greed | sentiment and news | the Fear and Greed index (`fear_greed_fetcher.py`) |

**Why this cannot leak:** it reads which columns hold values and their first and last dates; no strategy's decision reads it.

## 7. The AI
None.

## 8. Quality criteria
- Every row traces to a file and a line (counts match a plain listing of the folder).
- The same disk gives the same bytes.
- No kind is classed by hand: change a table, rerun.

## 9. Fixed inputs
The disk of 2026-12-10 (`trading-bot/local_data/`, 136 csv files); a hand-made folder of tiny files (the test).

## 10. Variants compared
None: one rule.

## 11. Who judges the output
The operator, on `validation/reading.md` (the catalogue against `ls` and `head -1`).

## 12. Done when (written before the run, 2026-12-10)
The proof must show, on the disk as it is:
1. **price, volume and calendar** available on the Kraken daily files for **all 24 coins** of
   `trading-bot/portfolios/v8_24coins/portfolio.json`, read by the workflow: yes.
2. **derivatives (funding)** available for **2 coins** (AVAX, SOL), from **2023-11-27**, bar 8h, venue Binance; read by
   the workflow: **no** (the Kraken venue drops the funding feed). If the count or the date differ, the reading says so.
3. **trades and the order book, on-chain, sentiment and news**: available for **no coin** (the taker-buy columns are
   empty; no fear-greed, recorder or on-chain file).
4. **other assets at the same time: no**, with the two lines.
5. The catalogue's counts (files, coins, files per kind) **equal** those of a plain listing (`ls`, `head -1`).
6. The tests: a hand-made folder gives the expected rows; the same disk gives the same catalogue twice (same bytes).

**Status: met** (2026-12-10; `validation/reading.md`: all six points as expected).

## 13. Open (for the operator)
1. **Add the three rows above to `data_available.md`'s column table** (funding_rate, mark_price, fear_greed): its table
   names `funding`, which no file has; the funding files' column is `funding_rate`. Until then they live here.
   On 2026-12-21: funding_rate and fear_greed are classed there (2026-12-17; `data_available.md`'s class is read first);
   mark_price is not. The table above is read by the code (`column_classes`), so it is left as it is.
2. **The funding on disk is Binance's** (AVAXUSDT, SOLUSDT): a Kraken backtest would look for Kraken Futures' file
   (`feed_registry.py`, `_FUNDING_VENUE_MAP`) and the Kraken venue drops the feed anyway. A derivatives hypothesis
   needs both a source (topic 16) and the engine to hand funding to a strategy on Kraken (shared code).
   On 2026-12-21: Kraken Futures funding for 48 coins is on disk (`krakenfutures_<SYMBOL>_funding_1h.csv`), read by the
   backtest on Kraken, and the venue drops no feed since 2026-12-17 (`venue_resolver.py`).
3. ~~Say *on disk* vs *handed to a strategy* in the definition~~: done 2026-12-10 (`information.md`'s five questions,
   with granularity and live availability, the operator: "Go for both").
4. **Open (found 2026-12-21, not decided): the committed catalogue is stale.** `catalogue.json` was built on
   2026-12-17 01:27, before rule 6 changed (02:53, `762984d5b46`): it says "macro and other markets: no", quoting the
   launcher line, and sentiment "no"; today's code gives yes for both. A rebuild would refresh it.

## 14. What this function does not do
It does not gather data, change the engine, or decide a request.
