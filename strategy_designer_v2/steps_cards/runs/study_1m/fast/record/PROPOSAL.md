# Direction 26, record: what to record from today (proposal, 2026-12-24; nothing built, nothing on the host)

**Answer.** Very little. Nearly everything we would think of recording can still be had later, free. One thing cannot, in practice: **Kraken Futures' book on the busy coins, moment by moment**. Recorded in its smallest useful form it is about 13 MB a day, and it answers a question about COST, not about a new bet: in 3 months no record can tell whether a strategy pays.

## What is recorded today
| | |
|---|---|
| The recorder in the repository (`deploy/kraken_recorder/`) | Kraken **spot**'s book (10 levels) and trades, 19 pairs, since 2026-07-27, on the operator's machine; about 57 GB a year by its own page |
| Does it serve the bot? | No: the bot trades Kraken **Futures**; ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE are not in it. No current strategy or study reads it. Its own planned use ("whales") was counted, in its log, as needing about 11 years at the coverage it had then |
| Is it still running? | I do not know: I have no access to the host |
| Tonight's two recordings | Directions 5 and 10, Kraken Futures, 25 coins; they end with their containers |

## Candidate by candidate
| What | Can it be had later, free? (tried today) | Record? |
|---|---|---|
| Trades and forced closures on Kraken Futures | Yes, each one, from 2022-03 | No |
| Book of Kraken Futures, quiet coins | Yes: every order placed, changed, cancelled, from 2022. One hour of GRT or ALGO: 16 s to 6 minutes | No |
| **Book of Kraken Futures, busy coins** | **On paper only.** One day of BTC, one page at a time: 11 hours for a day of 2024, **about 350 for 2026-12-22**; ETH 177, XRP 13, ADA 7 | **Yes, in short form** |
| Books elsewhere | Yes: OKX, 400 levels, offered from 2023-07 at least (BTC about 600 MB a day, GRT 16); Binance's depth in steps of 1 % from 2023-01 | No |
| Open contracts, long against short | Yes: Kraken's analytics from 2023-03, Binance every 5 minutes | No |
| Forced closures on Binance | No: not in its archive; its live feed refuses this machine (451) | No: Kraken's own are kept |
| Options quotes (Deribit) | Not free by the second; the expected-swing index is, by the hour | No: about 50 to 90 daily cases in 3 months say nothing |
| Announcements | Binance's carry their publication time to the millisecond | No |
| Posts | Not free | No: no question that 3 months would settle |
| **Kraken's funding rates** | **Only one year back** (data card) | Not a recorder: fetch them every 3 months. To check: when was it last done? |
| What our own models say each hour | Yes: candles are final, so a frozen model gives the same sayings later | No: **freeze** the model and its rules, dated, in git. That costs nothing and cannot be done afterwards |

## Size, measured (25 coins, 20 minutes, 07:41 to 08:01 Paris, no break)
| Form, compressed | MB a day | 90 days |
|---|---|---|
| Every message of the book, and trades | 1,773 | 160 GB |
| Ten levels a side, every 10 seconds | 16 | 1.4 GB |
| **Best price and size each side, every second when changed** | **10.3** | 0.9 GB |
| **All trades** | **2.8** | 0.3 GB |

A quiet holiday morning: count three times as much in agitated weeks.

## What 90 days can tell, and what they cannot
By the noise of 2024's hours, one moment an hour on 25 coins (`power.py`). The first figure if each coin goes its own way, the second if all go together; the truth is between.
| Over the next | Error of an average after 90 days, bps | Seen 8 times in 10 from, bps |
|---|---|---|
| 5 minutes | 0.1 to 0.5 | 0.4 to 1.4 |
| 20 minutes | 0.3 to 1.0 | 0.8 to 2.8 |
| 60 minutes | 0.5 to 1.8 | 1.4 to 4.9 |

A cost difference of 2 bps can be seen. A strategy of Sharpe 1 cannot: years (`../learning/PAPER_TEST.md`).

## THE RECOMMENDATION
**First a step that records nothing.** Kraken's history of orders can very likely prove a fill: in 4 sample hours (GRT, ALGO; 2024 and this week) all 531 trades name the resting order they hit, and all 531 orders are found with their time. So the place of a paper order in the queue can be followed order by order, which is what direction 5's recording cannot do (its answer lies between "filled when touched" and "filled when proven": 4.6 against 7.4 bps after 15 minutes). Do it on the quiet coins. **If waiting saves less than 1 bp there, stop: record nothing.**

**Then, if it passes, one recording:**
| | |
|---|---|
| What | Kraken Futures, public stream: best price and size each side every second when changed, and all trades |
| Coins | the 25 of the bot's research |
| Disk | about 13 MB a day; 1.2 GB for 90 days, 4 GB kept free for agitated weeks |
| Question | **An order the bot must do: at market at once, or resting up to 20 minutes and then at market: which costs less, unfilled ones counted, on busy and quiet coins, in calm and agitated hours?** |
| Worth | from 9.5 to 8 bps a side: +55 to +61 % a year in the study's table (finding 12, 2022 to 2026-08) |
| Rule, written now | change the bot's orders only if waiting saves 2 bps or more on the average, counting only fills proven by trades, and is not dearer in the most agitated fifth of the hours |
| Date of the answer | started on 2027-01-04: **2027-04-04**. A look at 30 days checks the machine, not the answer |
| Cost | no fee, no key, no order. A machine that stays on; direction 5's recorder already writes this and more, so the work is mostly the hosting |

**What breaks:** connections are cut (about once an hour here): two copies must run, and an hour with a hole in both is thrown away, never filled in. A full disk. Kraken changing its messages. A level's size does not say who left it: a proven fill is a lower bound on busy coins, where the history cannot help.

## For the operator to decide
1. The first step on past orders: yes or no (no disk, no host).
2. If it passes: where the recorder runs. Not beside the live bot unless its disk and network are checked first.
3. The spot recorder: keep it or stop it. Nothing reads it today; stopping it cannot be undone for the days missed. I would let it run if it costs nothing, and not build on it.

Measures: `sample.py`, `queue_check.py`, `power.py` and their `.json`. Limits: sizes from 20 minutes of one quiet morning; download times from 4 pages a coin and day, so rough; OKX's and Binance's files were listed, not checked inside.
