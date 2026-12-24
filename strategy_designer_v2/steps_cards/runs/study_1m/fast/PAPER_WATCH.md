# Paper watch: what could be written down from a given day on

Prepared 2026-12-24 for the operator. **Nothing is started.** No order, no key, nothing on the host, public prices only. It starts on the operator's word and reads no result from before its first day: the days since 2026-09-01 stay unread.

**In plain words.** No candidate can prove itself in a few months. The first honest answer comes in the middle of 2028, from one line only: buying after nearly all coins fall together in a market already shaken. I recommend writing down that one event, about 23 times a year, with two notes beside it. The other lines would need until 2033 or later at the size they showed, or cost too much to run.

## The candidates
Sizes are those seen in 2022-26, after cost, for each 100 $ put in a bet. Dates: events needed for an answer that is right 8 times in 10 (one side, 5 in 100), from January 2027 at the pace seen; a later start moves them by as much. **Read the "half" column:** what is found on past years is usually smaller afterwards (0.4 of it, fact C1).

| Line | The one figure written, and when (UTC) | A year | Size seen (error) | Answer if the size holds | Answer if half | What makes us stop |
|---|---|---|---|---|---|---|
| **A23** nearly all coins fall together | at the hour H when over 67 % of the 24 coins are agitated and down over 24 h: their average move from H+1 h to H+25 h | 23 | +0.96 $ (0.48) | 169 events, 2034 | 673, 2055 | alone, too slow to judge |
| **B26** the same, market already shaken | the same event; at H, agitation at or above the middle of all earlier events (1.537 today) | 8 | +3.24 $ (0.74); the quiet ones -0.31 $ | **13 events, mid-2028** | **51, end of 2032** | the shaken events' average is under 0 at the 13th |
| B25 dollars still traded | the same event; at H+12 h, dollars traded in the 12 hours against the coins' habit; then the move from H+12 h to H+25 h | 23 | many less few: 2.5 to 2.8 $ (0.8 to 1.1) | 74 to 104, 2030 to 2031 | 2039 to 2044 | a note, not judged |
| A36 against the crowd at week-ends | Saturday 00:00: share of accounts long; the average coin to Monday 00:00 | 52 | +0.55 $ (0.27) | 341, 2033 | 2053 | not worth starting |
| A21 a rise that bitcoin leads (frozen) | 00:00 of the first hot day: bitcoin's 30 days less the coins'; the average coin for 5 days from 01:00 | 4 | about +4.7 $; 6.1 $ of swing | 11, 2029 | about 41, 2037 | under 0 at the 11th |
| The vote of 573 daily ideas (frozen) | each 00:00: the average voice; the average coin from 01:00 to 01:00 | 365 | Sharpe 1.15 | 4.7 years, 2031 | 19 years | under 0 at the end |

- A23, B26 and B25 are the SAME events: one row serves three questions, and they are not three proofs.
- **B26 waits for the checker's answer, due today at 18:00 Paris.** Known against it: one of 27 things read, large on one list of falls only, nothing on 8 other kinds of fall. If it is broken, nothing on this page is worth starting.
- The learning model has its own page (`learning/PAPER_TEST.md`): 6 years at the Sharpe it showed.

## My recommendation
**Write down one event, the shared fall, with two notes: shaken or quiet (B26, judged), many or few dollars after 12 hours (B25, shown).** Leave the week-end and the vote. Leave bitcoin's rise too: it could be added for almost no work, but 4 events a year say little before 2029.

What one row holds: H; the 24 coins' share; agitation and its middle; prices at H+1 h, H+12 h, H+25 h on Kraken (last trade and mark); the dollars' figure; cost by coin; the net result; the day the row was written. Rows are added, never changed. A missing price is written as missing.

**How it is judged, fixed now:** once at the 13th shaken event (stop if the average is under 0), and once at the 51st (it stands if it is above 0 by 1.65 errors). At the 13th, a line worth nothing is stopped 1 time in 2; one true at half its size is stopped by mistake 1 time in 10.

**What it would change:** the bot is already in these falls (a third of its gain, B27). A yes would speak for holding more in the shaken ones, not for a new strategy.

## Starting without reading the unread days
The sign needs 30 days of prices and a limit learned on 12 months. Two ways:
| Way | Consequence |
|---|---|
| **A, recommended:** the first 30 days only warm up; the limit stays the one of 2026-08-31 (1.249) until there are 12 months of new days | no unread day is touched; the first row comes a month after the start. Tried on 2022-26, a limit fixed for a year gives +0.94 $ (0.52) on 102 events, against +0.94 (0.48) on 110 |
| B: use the days since 2026-09-01 as inputs, printing nothing of them | rows from the first day, but the unread days are opened by a program: the operator's decision |

## Where it could run
Every price needed is kept in public archives with its date, so **once a week is enough**, not every hour. A missed week can be filled in, marked late.

| Place | Cost | What breaks |
|---|---|---|
| **A scheduled job on GitHub, once a week (recommended)** | no AI in it, so it does the same thing each time; GitHub does not charge public repositories for its standard machines | it must be in `master` (operator's merge); GitHub switches scheduled jobs off after 60 days without activity in a public repository; whether Kraken and Binance answer from its machines is NOT tested |
| A scheduled cloud session, once a week | one short session a week, counted on the operator's plan; I have not measured it | a session can fail to start, or "repair" what it should only report; it rebuilds its tools each time |
| By hand, once a month | nothing | it is forgotten |

What breaks in all three: a source that closes (Deribit's hourly history stopped answering today), a coin renamed or taken off Kraken (kept at its last price, and said). **The repository is public: the log would be too.**

## What the operator decides
1. Start this one line, or not. If yes: way A or B, and where it runs.
2. If yes, the script is still to be written and tested on days up to 2026-08-31, where it must give back the 109 known events, before its first day.

Figures: `paper_watch/size.py` and `size.json`; bitcoin's and the vote's dates are their own files' (`calm/tables/`), the "half" ones worked out from them. Definitions: `design_check/RUN.md`, `falls/RUN.md`, `falls/wait/RUN.md`, `crowd_long/RUN.md`, `calm/frozen_*.md`.
