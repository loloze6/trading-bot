# Paper watch: what could be written down from a given day on

For the operator, 2026-12-24, brought up to the checker's answer (`checker/CHECKS.md` part 14). **Nothing is started.** The days since 2026-09-01 are unread.

**In plain words.** I recommend starting nothing. One rule deserves to be kept: when two thirds of the coins have fallen by a usual day, buy an hour later and sell a day later. The checker found it holds. But at 23 falls a year, new days would need until 2035 to prove it, and until 2061 if its true size is half. A log adds nothing meanwhile: every price it would hold stays in dated public archives, so the same table can be made on any later day. What must be done now is to fix the rule in writing; that is done below.

## The rule kept, fixed from today: B19
| | |
|---|---|
| A coin is under its line | agitated (24 hours of hourly moves over 30 days, highest fifth of the 365 days before the month) and down over 24 hours by more than its usual day (the middle daily move of its 30 days) |
| A fall | two thirds of the 25 research coins under their line, read each quarter of an hour, none in the 24 hours before |
| The bet | buy the coins under their line, equal parts, one hour later, two at the latest; sell 24 hours after buying |
| Judged | the net average over 0 by 1.65 errors, each coin's cost of those hours paid, on falls after the day this page is committed; read once, at the 197th fall |
| A note beside, not judged | shaken or quiet: agitation at the fall over the middle of all earlier ones (B26) |

**Why B19 and not A23.** They are nearly the same moments; one had to be chosen.
- B19 asks each coin for a real fall, a usual day. A23 takes any coin that is down, however little.
- It was the steadier on the coins traded at the time, dead ones in: +2.27 % (0.85) in 2018-21 and +1.14 (0.46) since, against +1.15 (0.74) and +1.02 (0.49), before cost.
- Its price in time is known: 2 hours late +1.13, 4 hours +0.58, 8 hours +0.22.
- Against it: its two thirds and its hour were chosen after 28 cells had been seen; without its 5 best falls it is +0.33 % net (0.42).

## When each line would say something
Falls needed to be right 8 times in 10 (one side, 5 in 100), from January 2027.

| Line | A year | Size, after cost (error) | If the size holds | If half |
|---|---|---|---|---|
| **B19, the rule** | 23 | +0.84 % a fall (0.47) | 197 falls, 2035 | 786, 2061 |
| B26, shaken less quiet, the checker's 1.3 % | 23 | gap 1.3 % | 347, 2042 | 1,387, 2088 |
| the same at the 3.5 % it was found with | 23 | gap 3.55 % (0.94) | 47, 2029 | - |
| B25, many dollars traded less few | 23 | gap 2.5 to 2.8 % (0.8 to 1.1) | 2030 to 2031 | 2039 to 2044 |
| A36, against the crowd at week-ends | 52 | +0.55 % (0.27) | 2033 | 2053 |
| A21, a rise that bitcoin leads | 4 | about +4.7 % | 2029 | 2037 |
| The vote of 573 daily ideas | 365 | Sharpe 1.15 | 2031 | 2045 |

**What changed since this morning's page:** it recommended one line because the shaken half could answer in mid-2028. That hung on the 3.5 % gap. With 1.3 %, which new moments do not even show, that early answer is gone.

## What I recommend
1. **Start nothing.** After 3 years, 68 falls, the average would still carry an error of 0.58 %. It would then be under 0 in 7 cases of 100 if the rule is worth what was seen, 23 if half, 50 if nothing: no decision could rest on it.
2. **Keep the rule above unchanged.** Read once from the archives, whenever the operator wants a first look, it gives the same rows a log would have given.
3. **The use that does not wait:** the bot already buys these falls, at midnight, often half a day late, when little is left. Whether its fall strategies would gain by acting within two hours is a question for its own backtest, on the years on file. That proves nothing new about the fall; it says whether the bot loses by being late.

**What is lost by not logging:** if an archive closes, its prices are gone. Kraken's order books of past falls could still be read back to 2022 today; nobody promises it for later. If the operator wants that insurance, the smallest form is one script run by hand every three months that saves the raw prices of the falls and shows no result.

## If the operator prefers to start
One row a fall, once a week, from the archives. The first 30 days only warm up, and the limit of agitation stays the one of 2026-08-31 for a year, so that no unread day is opened (tried on A23's falls of 2022-26: +0.94 % against +0.94). A weekly GitHub job with no AI in it, merged into `master` by the operator; not tested there. **The repository is public, so the log would be too.** The script is not written; it must first give back the 105 known falls.

Figures: `paper_watch/size.py`, `paper_watch/checked.py`; definitions: `checker/fall_hour.py`, `calm/RUN.md`, `falls/RUN.md`, `falls/wait/RUN.md`, `crowd_long/RUN.md`, `calm/frozen_*.md`.
