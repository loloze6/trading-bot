# Dig 8, `crowd_long`: why does the market do worse when most accounts are long?

An observation (BRIEFS.md rules 19 to 21), 2022-01 to 2026-08, each year apart: **these years prove nothing alone.** Judges: 15 coins outside our 25 (other accounts, the same market) and bitcoin's own accounts, 2020-10 to 2021-12 (other years, one coin). No rule is proposed. Nothing after 2026-08-31 was read.

**In plain words.** The accounts of Binance's perpetuals are nearly always long (60 to 72 of 100). They buy falls and sell rises within the week. The more of them are long, the less the market gains in the next hours. This is not the last price moves in disguise: with those taken out the sign is a little stronger. But it is small, it has faded since 2024, it does not pay its cost, and on the other 15 coins it is not there from 2024 on at 24 hours. It is strongest at week-ends; that is the one lead left, not a proof.

| Script (definitions, guesses and marks in its header, written before its results) | What it gives |
|---|---|
| `fetch.py` | accounts, all and large, by the hour: our 25, 15 others, bitcoin from 2020-09 |
| `falls.py` | `falls.md`: do shared falls go on when the crowd buys them? |
| `crowd.py` | `crowd.md`: who, when, what is left, how long, where, coins against coins, judges, two factors |
| `judge.py`, `attack.py`, `weekend.py` | the week-end: marks, attack, is it a trend? |

## What was found
1. **Shared falls: the crowd does not tell which go on.** 47 falls, one vote each: accounts bought in 70 of 100, as in any falling day (69). 20 readings, none under 5 of 100 by luck. With 47 falls only a large effect could show.
2. **Who.** Large accounts counted by number are the same crowd (link 0.91 to 0.98). Large accounts counted by MONEY were another one in 2022-23 (link -0.1) and have joined it since (0.5 to 0.6): long 49 of 100 of their money in 2022, 66 in 2025.
3. **When.** After falls: link with the market's last 24 hours -0.43, -0.50, -0.29, -0.27, -0.04 (2022 to 2026). Over a month it goes the other way: +0.17 to +0.58, they are longer after rising months. The last moves explain 33 to 57 % of the sign.
4. **What is left, next 4 hours.** The part the last moves explain says nothing; the rest says it all. So it is not the trend turned round.

| Link with the next 4 hours (errors) | 2022 | 2023 | 2024 | 2025 | 2026 | all |
|---|---|---|---|---|---|---|
| the sign as it is | -0.063 (3.3) | -0.056 (2.7) | -0.020 (0.8) | -0.042 (2.1) | -0.025 (0.8) | -0.041 (4.0) |
| the part the last moves explain (past only) | +0.004 | +0.007 | +0.001 | +0.007 | -0.007 | +0.003 (0.2) |
| what is left (past only) | -0.059 (2.5) | -0.090 (4.4) | -0.025 (1.1) | -0.056 (2.5) | -0.021 (0.7) | -0.050 (4.8) |

5. **How long.** Mostly the first 8 hours (each stretch about 4 errors), a little to 24 (1.8), then nothing.
6. **The judges: both marks fail.** Market of the 15 others, what is left, next 24 h: -0.045 (1.8), under 0 in 3 years of 5 (2024 +0.007, 2026 +0.051). At 4 hours, no mark, it is there: -0.033 (3.1), 5 of 5 but nothing in 2024 and 2026.
7. **Coins against coins: the other way, and only the last moves.** The coins with more longs do BETTER in the next 4 hours (+0.014, 6.0; judges +0.017, 6.0); with the coins' own last moves out, 0.000 for both.
8. **Money.** Against the crowd at its extremes, one day, on ours: +6, +20, -12, 0, -14 bps a dollar x 0.4 to 0.8 of the account = +0.03, +0.16, -0.10, 0.00, -0.10 % a day. On the judges +0.04, +0.22, -0.22, -0.06, -0.22. Coins against coins loses its cost every year.
9. **Week-ends.** On ours, next 24 h, -0.181 (4.3) at week-ends, -0.043 in the week. It was one state of ten, so it was given two marks, and passed both: the judges -0.138 (3.2), 5 years of 5; bitcoin 2020-21 -0.190 (2.7).

| One vote a week-end (Saturday 00:00 to Monday 00:00 UTC, against the crowd's side of its usual) | all | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| net bps a dollar traded, ours (error 13) | +27 | +85 | +43 | +3 | -24 | +43 |

   x 0.29 of the account traded a day = 0.08 % a day. Worst week-end -18.9 % of the account.
   - It holds an hour late (+22), 9 neighbours of 9 are over 0 (+8 to +47), luck gives as much 0.3 times in 100, other two-day votes of the week give nothing (-1, -26).
   - **It is weak where it matters:** without its 10 best of 234 week-ends, +4; nothing in 2024, a loss in 2025; the judges +14 (15), within error.
   - **Part of it is the week-end's own trend.** Against the crowd is WITH the last move, for they buy falls. With the last 24 hours alone, 2022-26 gives +57 bps a bet before cost (2.2). With one taken out of the other each keeps -0.12 (1.8) and +0.11 (1.6). With all five last moves out, the vote gives -4.5. That trend, put to 2018-21 with a mark, FAILS: -3 bps (0.1).

## A fault, and one reading taken out
- `attack.py`'s test "does the trend do as well?" was on the wrong side: AGAINST the last moves, while against the crowd is WITH them. Its line "the trend's vote does as well: False" means nothing. `weekend.py` repairs it.
- `falls.py` first had a reading "still shared at 12 hours" that kept falls by their total length, known only later. Taken out, not used.

## Facts, in the register's columns
| # | Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|---|
| K1 | The crowd's behaviour in a shared fall does not tell whether it goes on | 47 falls, 5 signs x 4 horizons, none under 5 of 100 by luck; they buy 70 of 100 of them, as any fall | 2022-01 to 2026-06, 25 coins | - | only a large effect could be seen | buy A23's falls without asking the crowd | `crowd_long/falls.md` |
| K2 | The crowd's sign on the market is about positions, not the trend turned round | next 4 h: what is left -0.050 (4.8), the part the last moves explain +0.003 (0.2) | 2022-26, 25 coins; judges -0.033 (3.1) | measured: it is not the last moves; who loses to whom: unknown | gone after 24 h; 2024 and 2026 about 1 error; at 24 h the judges' mark fails | a small sign for the next 8 hours, beside others | `crowd_long/crowd.md` |
| K3 | Between coins the crowd says nothing of its own | with the coins' last moves out 0.000 (0.1) and 0.000 (0.2) | ours and 15 others | measured: they buy what fell, and what fell comes back a little | - | do not choose coins by the crowd | `crowd_long/crowd.md` |
| K4 | Large accounts' money was against the crowd in 2022-23 and has joined it | link -0.1 then 0.5 to 0.6; long 49 of 100 of their money in 2022, 66 in 2025 | 25 coins | unknown | large less all: +0.108 (2.6) on ours, all in 2022-23; its two marks fail | A3's "large against all" had its reason in 2022-23 only | `crowd_long/crowd.md` |
| K5 | LEAD: the crowd's sign is strongest at week-ends | link -0.181 (4.3); judges -0.138 (3.2); bitcoin 2020-21 -0.190 (2.7), two marks passed; one vote a week-end +27 bps a dollar (13) x 0.29 a day | 2022-26; 2020-10 to 2021-12 | part is the week-end's trend, which was not there in 2018-21 | 2024 +3, 2025 -24; +4 without the 10 best of 234 | to watch on paper if anything; not a strategy | `crowd_long/judge.md`, `attack.md`, `weekend.md` |

## Limits
- Accounts of one exchange, Binance; one account is one vote whatever its size. The file starts 2021-12 (bitcoin 2020-09): no old years for the market as a whole.
- The judges share ours' market: 2022-26 seen on them is not a new period.
- Looked at: 255 cells in `crowd.md`, about 130 in `judge.md`, 24 votes in `attack.md`, 7 in `weekend.md`, 20 readings in `falls.md`; seven marks in all, two passed.
- Funding is in the attack only (it changes nothing: +27.7 against +27.3).
