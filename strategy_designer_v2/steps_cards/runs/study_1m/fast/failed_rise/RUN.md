# Dig 10, `failed_rise`: what does a coin market that falls alone reward? (2026-12-24)
Observed, 2018-01 to 2026-08; proves nothing alone. The 50 pairs most traded at the time (8 in 2018, 28 in 2019), dead ones in, stocks and metals out; daily closes; one vote a day of signal. Questions and guesses committed before each look (`look.py`, `shorts.py`, `why.py`).

**In short**
1. **A rise that fails says nothing.** Neither the coin nor the market does anything special after it: nearly the same as A34, the year decides.
2. **WITHDRAWN the same evening: "a rise that holds turns against its buyers in the hard years".** It came from choosing the coins that had not fallen for 3 days. Taking every new high, nothing turns (section 2b).
3. **The bot's shorts do not earn little in the hard years: they earn as much a dollar as its longs, and half of its gain.** What went is the longs' gain, and a short has less to win than a long had.

## 1. After a new 20-day high (look.md; bps in 5 days, errors from 0)
FAILED: closes back under the old high within 3 days (2,039 cases, 880 days). HELD: does not (2,367 cases, 920 days).
| | 2022 | 2025 | 2026 | 2023 | 2024 | 2018-21 by year | hard three | six others |
|---|---|---|---|---|---|---|---|---|
| ordinary day | -179 | -91 | -67 | +105 | +105 | -180, +25, +204, +333 | | |
| FAILED: whole move | -302 | -176 | +106 | +75 | +145 | +156, -44, +469, +138 | -126 (1.4) | +176 (2.3) |
| FAILED: the coin's own | +32 | +43 | +224 | -84 | +101 | +18, +13, +38, -136 | +98 (1.7) | -14 (0.4) |
| HELD: whole move | -337 | -246 | -406 | +124 | +150 | -90, +190, +503, +473 | -332 (3.0) | +300 (3.6) |
| **HELD: the coin's own** | **-85** | **-67** | **-294** | -24 | +68 | +233, +179, +179, +75 | **-150 (2.2)** | **+97 (2.6)** |
- Failed, year's average out: +14 bps at 5 days (0.2), +41 at 10 (0.4). By the mark fixed before, no fact of its own; and not quite "the same as A34" either: the years follow their own average at 0.59 (5 days) and 0.82 (10 days), 0.6 was asked at both.
- Guess before: the failed coin would lag by 20 to 60 bps. Wrong: 0.
- The market itself: 40 failures of the average coin, 51 of bitcoin in 9 years: less the year -223 (1.1 errors) and -191 (1.6) in 10 days. Too few to tell.
- 180 cells, 28 beyond 2 errors; 200 random slides give 10, 19 in 95 of 100, 25 at most: there is something, and most of it is in HELD.

## 2. Why does a rise that held turn? (read section 2b first: it does not, once nothing is chosen) (why.json; a look that starts from what was seen: it can explain, not prove)
- **It is the new high, not strength.** The coin of the same day with nearly the same 20-day gain and no new high does nothing: +20 (0.3) and +1 (0.0). Strength over 20 days says nothing of the next 5 in either kind of year (links -0.006 and -0.028).
- **In the good years it is the large coins' highs that go on:** the 25 most traded +195 (3.9), places 26 to 50 -44 (0.7). In the hard years both fall behind, -115 and -141.
- **Nothing known that day explains it** (six things, mark: 2 errors in both kinds of year). The nearest, as guessed: the average coin under its 200-day mean. In the hard years -197 (2.6; 204 days) under it, +83 (0.8; 41) over it; in the other years no difference (+132, +82). So it does not tell the hard years beforehand.
- Not a few cases: without the 10 heaviest days -145 (2.5) and +42 (1.2): the hard side stands, the good side leans on few days. One day later: -106 (1.4), +52 (1.3): it fades.
- **Guess at why:** in a good year new money meets a new high; in a hard one the high is where holders sell.
- **Two factors**, sold against the average coin in the hard years: 150 bps before costs, 112 after four trades (error 68), about 92 days a year. With 1 % of the account on each side: 0.003 % of the account a day; with 10 %, 0.03 %. And the kind of year must be known, which nobody can.

## 2b. The correction (who.py `check`, a38.py)
| own part, bps (errors) | 2022 | 2025 | 2026 | hard three | six others |
|---|---|---|---|---|---|
| Coins that HELD, 5 days after (known at day 3) | -85 | -67 | -294 | -150 (2.2) | +97 (2.6) |
| Coins that FAILED | +32 | +43 | +224 | +98 (1.7) | -14 (0.4) |
| **EVERY first high, days 4 to 8, nothing chosen** | -24 | -12 | +36 | **-1 (0.0)** | **+51 (1.6)** |
| A held coin less its twin of the same last 3 days, no high (198 and 532 days) | | | | -20 (0.2) | +62 (0.9) |
- Held and failed cancel in the hard years: it is not the high that turned. The first twin had the same 20-day gain, not the same last 3 days: that was the hole.
- What is left of the -150 sits in the coins that had run 10 % or more beyond the others in 3 days: -453 (2.8; 74 days); the rest -56 (0.9). In the good years the same extreme runs gave +347 (1.4). A cut made after the fact on 74 days: a lead, no fact.
- Found because plain.py, where the coins at a high are simply bought, showed nothing of the kind.


## 2c. The large coins' highs in the good years (large.py; after the checker's count)
The 25 most traded, own part in 5 days, bps (errors); "good" = the six years outside 2022, 2025, 2026.
| | six good | hard three | 2022 | 2025 | 2026 |
|---|---|---|---|---|---|
| Held, from day 3 | +163 (3.4) | -100 (1.3) | -49 (0.6) | +81 (0.8) | -336 (1.8) |
| Held, the coin's usual swing with the market taken out | +168 (3.4) | -106 (1.3) | -18 | +66 | -368 |
| **Every first high, days 4 to 8, nothing chosen** | **+80 (2.2)** | +4 (0.1) | **+103 (1.8)** | **+60 (1.1)** | -192 (1.4) |
| Every first high, days 9 to 18 | -65 (1.4) | -78 (1.0) | -9 | +5 | -290 |
- **What is missing in the hard years? In 2022 and 2025, nothing:** with no choice made, large coins' highs went on there as in the good years. Only 2026 differs (79 days, 1.4 errors). "Good against hard years" is not the right cut.
- The good years' part is halved once nothing is chosen, and **leans on 10 days**: +49 (1.1) without them. 2020 and 2023 have little or none (+70, -23).
- Not swing: coins that held move 0.97 for one with the market, and taking it out changes nothing (my guess of a third was wrong).
- Not bitcoin's rise: more after bitcoin had FALLEN for 20 days (+443, 2.9; 75 days) than after it had risen (+112, 2.6).
- Places 26 to 50: nothing in days 4 to 8 (-13, -20).
- The checker's 2022 (-16) against mine (-85): its code run on my data gives -82, so the gap is in the prices or the lists, not in the count. My 84 days are in `held_2022.csv` for it to compare.

## 3. The bot's shorts (shorts.md)
Bps a dollar held a day. "No choice" = the same coins sold on the year's average day.
| | 2018 (4 months) | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| sold, % of its dollars | 50 | 34 | 21 | 26 | 37 | 33 | 27 | 33 | 41 |
| short: no choice | 50 | -8 | -45 | -54 | 26 | -24 | -24 | 7 | 5 |
| short: choice of days (error) | 108 (98) | 26 (24) | 58 (14) | 69 (29) | 16 (26) | 24 (12) | 22 (29) | 7 (19) | 9 (17) |
| **short: net, costs and funding in** | 151 | 12 | 12 | 13 | **35** | -7 | -7 | **6** | **6** |
| **long: net** | -27 | 41 | 77 | 80 | **21** | 42 | 62 | **12** | **0** |
| account, bps a day: shorts, longs | 0.97, -0.16 | 0.06, 0.41 | 0.02, 1.45 | 0.03, 1.25 | 0.51, 0.48 | -0.13, 1.60 | -0.13, 2.69 | 0.11, 0.49 | 0.26, -0.02 |
- **Neither guess holds as worded.** (1) "Shorts do not pay": true in five years of nine for a plain short, not in 2022, 2025, 2026. (2) "Written on rising years": it sells 33 to 41 % of its dollars in the hard years, and its choice of days on that side is above 0 in 9 years of 9 (+22 bps, 2.7 errors, all years).
- **The hard years together: shorts +13 bps net a dollar, longs +10.** Shorts look small because longs once made 40 to 80. A plain short of our coins had only 7 and 5 bps a day to give in 2025 and 2026; a plain long had 25 in 2023 and 2024, 43 to 52 in 2020 and 2021.
- **What shrank on both sides is the choice of days:** shorts +58, +69 (2020, 2021), then 16, 24, 22, 7, 9; longs about 45, then 23 and 8. Errors of 10 to 30 a year: the drop is seen on both, not proven on either.
- It adapts: the share sold in a quarter follows the coins' move of that quarter (link -0.61), hardly the 2 years before (+0.28). 34 of its 94 strategies sell, 17 of them for half their dollars or more, 7 never buy.
- The coins of the time fell more than ours: a plain short of them gave 18 and 9 bps in 2025 and 2026 (17 and 8 net of funding).
- Limits: "held" is the position at the close before, so trades inside a day are poorly seen; every strategy was confirmed on all these years: the level of the choice is flattered.

## The squeeze
Largest rise in 10 days among the coins of the time: Dogecoin x 7.8 (January 2021): a short of 1 % of the account loses 6.8 % of it. After a failed high: Dogecoin x 4.8 (April 2021), 3.8 %. After a high that held: Hedera x 3.5, 2.5 %. By closes; higher inside a day. Coins outside the 50 most traded did worse (F5: x 40).

## Facts for the register
| Fact | Size and error | Years, coins | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| A rise that fails says nothing of its own | own part in 5 days +21 bps (0.7), 10 days 0 (0.0); year out +14, +41 | 2018-26, 50 of the time, 880 days | measured | the market itself: 40 to 51 cases | do not sell a failed high | `failed_rise/look.md` |
| (withdrawn) A new high that holds trails the others in hard years | every first high, days 4 to 8: -1 (0.0) hard, +51 (1.6) others | 2018-26 | the -150 came from choosing coins that had not fallen for 3 days | - | choose nothing between the event and the reading | `failed_rise/a38.json` |
| **In hard years the bot's shorts earn as much as its longs** | net 13 against 10 bps a dollar a day; 0.51/0.48, 0.11/0.49, 0.26/-0.02 bps of the account a day | 2018-26, replay | measured: what went is the longs' gain | errors about 12 | corrects "its shorts earn little" | `failed_rise/shorts.md` |
| **A coin at a new 20-day low goes on falling behind the others, for less than it costs to trade** | its seller, before costs, bps a day: +19 (2.7) and +16 (2.1) in good and hard years on the 50 most traded; **+13.8 (2.6) on places 51 to 100, not used to find it**; net there +2.0 (0.4) | 2018-26; 2020-26 | unknown | half the money changes hands a day: 11.5 bps of assumed cost | when to leave or not to buy a coin already decided on; not a trade | `failed_rise/low.json` |
| Plain rules tell days apart no better than luck since 2021, in good years and hard | average size 1.17, 1.14, 1.44 in 2018-20, 0.49 to 0.80 since; luck 0.7, 95th 1.1 | 7 rules | guess: more machines read the same prices | seven rules only | what the bot still reads is not in plain ones | `failed_rise/plain.md` |
| **A new high that holds is made by new contracts and hurried buyers, with most accounts going short; less so each year** | open contracts +11, +8, +7, +6, +4 % in 2022 to 2026 beyond the average coin; accounts long over short -20, -17, -12, -8, -3 % | 25 most traded, Binance; same on 50 | measured; why it shrinks: guess, the crowd that sold rises is leaving (with A35, fading too) | says nothing of what follows (0 of 7 things) | who is on the other side of a trend, and that it thins out | `failed_rise/who_25.md` |
| Its choice of days on shorts is above 0 in 9 years of 9, shrinking | +22 (2.7) over all; 16, 7, 9 in the hard years | same | - | flattered: confirmed on these years | - | `failed_rise/shorts.md` |

## 4. Is the bot's lost choice of days in the coins at a high? Mostly there, not proven (days_split.md)
Longs split by the coin at the close before: a new 20-day high in the last 5 days, or not. Good years: 2019-21, 2023, 2024.
| | choice of days, bps a dollar (error): good, hard | bps of the account a day, net: good, hard |
|---|---|---|
| longs, coin at a high | +56 (19), +20 (15) | 0.94, 0.12 |
| longs, not | +24 (12), +28 (10) | 0.54, 0.24 |
| shorts, coin at a new low | +31 (19), +20 (19) | -0.01, 0.27 |
| shorts, not | +32 (10), +1 (8) | -0.03, 0.03 |
- 74 % of what the longs lost between good and hard years sits at highs (two thirds were asked), but the choice of days there falls by 1.5 errors only (2 were asked). **By the mark: not proven the same thing.** Outside highs the longs' choice did not move at all.
- The one clear drop is on the shorts of coins NOT at a low, those that sell against a coin's strength or in the middle: 2.5 errors; +52 (12) to 2021, +9 (8) since. It goes with time, not with the kind of year (2023: +33).
- The part of the account that is long at highs is the same in both kinds of year (1.2 and 1.3 %): the bot does not step back from them.

## 5. Do any plain rules still tell days apart? Not since 2021 (plain.md)
Seven rules nobody wrote for the bot, on the 50 coins of the time, held one day.
| | good years | hard years |
|---|---|---|
| Follow the last 1, 5, 20 days, bps a dollar a day (errors) | -22 (2.9), +7 (1.3), +14 (2.1) | +2 (0.2), -8 (0.8), -3 (0.3) |
| Buy at a new high; sell at a new low | +2 (0.1); +21 (1.9) | +6 (0.4); +17 (1.2) |
| Buy a fall in agitation; hold the week-end | +79 (1.8); +1 (0.1) | +99 (0.6); -2 (0.1) |
- "Following stopped paying": no. The five following rules together gave +2 (0.4) in good years and +1 (0.2) in hard ones: there was nothing to stop.
- **"Harder for any rule": yes by the mark, and the break is a date, not a kind of year.** How much the seven rules tell, whichever way (average errors; luck's middle about 0.7, its 95th about 1.1 to 1.25): 2018 to 2020 1.17, 1.14, 1.44; 2021 to 2026 0.72, 0.80, 0.59, 0.69, 0.54, 0.49. Only 2020 passes luck alone; no year since comes near.
- The coin's own part keeps one steady thing: a coin at a new low goes on falling behind the others, +19 (2.7) and +16 (2.1) bps a day for its seller, above 0 in 9 years of 9. Under its cost if traded each day.

## 6. Who trades at a new high that holds? The same people in both kinds of year, fewer each year (who_25.md, who_50.md)
Binance's perpetuals, less the average coin on the same days; from the day of the high to day 3 against the 20 days before; 101,683 coin-days of open contracts and accounts. The 25 most traded (50 beside it says the same).
| | 2022 | 2023 | 2024 | 2025 | 2026 | hard less others, errors |
|---|---|---|---|---|---|---|
| dollars traded | x 1.9 | x 1.7 | x 1.5 | x 1.6 | x 2.1 | 1.7 |
| hurried side that buys, points | +0.7 | +0.5 | +0.5 | +0.4 | +0.6 | 0.9 |
| **open contracts** | +11 % | +8 % | +7 % | +6 % | +4 % | 0.3 |
| **accounts long over short** | -20 % | -17 % | -12 % | -8 % | -3 % | 1.4 |
| open contracts, the 5 days AFTER | -7 % | -2 % | 0 % | -1 % | -6 % | 2.6 |
- **A high that holds is made by hurried buyers and NEW contracts, and most accounts go short against it.** So new money, not closed shorts: my guess was wrong. Nor does spot step back more in the hard years (0.0).
- **Nothing passes the mark:** none of the seven things known that day differs between the kinds of year by 2.5 errors, and none goes with what the coin does next (links within 1.8 errors, both lists).
- **What moves is time.** Both the new contracts and the accounts that sell the high shrink each year from 2022 to 2026, on the 25 and on the 50 (50: contracts 16, 12, 9, 8, 3 %; accounts -21, -18, -14, -7, -1 %). Seen after the fact, five points: the crowd that used to sell the highs is leaving.
- After a high in the hard years contracts are closed faster (2.6 errors on the 25, 1.4 on the 50): the one difference found, and it is known only afterwards.

## 7. Dig 10b, the new low, judged on places 51 to 100 (low.py, low.json; frozen before): IT MISSES
Before costs the fact is there again on coins that did not find it: +13.8 bps a day for the seller of a coin at a new 20-day low against the average coin (2.6 errors; above 0 in 6 years of 7, 2020 to 2026-08; +15.5, 1.9, in 2022, 2025 and 2026). After assumed costs (18 to 26 bps a side, half the money changing hands each day) +2.0 (0.4 errors), and +4.2 (0.5) in the three hard years: 2 errors were asked of both. Stopped there, as said; (a) to (e) not read.

## 8. Dig 10c: does the bot lose by holding coins at a new low? A little, and not where it can be used (bot_low.md)
Days already read, 25 coins; expected outcome written first. One vote a day; bps a dollar held a day, error in brackets.
| The bot's longs | 2018-21 | 2022-24 | 2025-26 |
|---|---|---|---|
| Money on coins at a new 20-day low (fall family) | 18 % (29) | 23 % (35) | 26 % (35) |
| Net gain, coin at a low; not | +103 (40); +64 (19) | +41 (22); +49 (16) | +23 (19); +1 (13) |
| of it the average coin's move | +107; +71 | +56; +50 | +36; -3 |
| **The coin's own part, low less not, the same day** | -32 (19) | **-21 (6)** | -3 (10) |
| Longs moved off the lows onto the bot's other longs, bps of the account a day, net | -0.06 (0.09) | +0.27 (0.12) | -0.13 (0.14) |
| The bot itself | +2.65 | +1.72 | +0.33 |
- **The fact is in the bot:** the same day, its coins at a low do worse than its others in 8 years of 9 (2022-26 -14, error 5; 2026 is the exception, +29).
- **It does not make those longs bad:** they earn as much as the others or more, because the bot buys them on days when the whole market comes back.
- **The swap is NOT LARGE by the mark:** 2022-26 +0.13 bps of the account a day (0.10), a tenth of the bot's gain but 1.3 errors; under 0 to 2021 and in 2025-26; 2022 makes nearly all of it. Two factors: 0.54 % of the account moved a day x 24 bps = 0.0013 % a day; it adds 0.10 % of trading a day, almost nothing.
- Shorts: 40 to 48 % of their money is on coins at a low already, and pays there (+16 against -2 since 2022, errors 15 and 7). Moving the rest onto them: -0.02 (0.02). Nothing.
- **B14:** not explained. With my plain "fell by more than its usual day" the coins held more do -9 (11) since 2022, not -35; +2 (13) without the lows, -15 (12) among them. The right direction, inside the error.
- Our 25 coins were alive in 2026: all came back from their lows, which flatters buying them. On the coins of the time the own part would be worse (low.py: -14 a day before costs, places 51 to 100).

Not looked at: highs of 50 or 100 days; hours; what the open contracts do at a high that holds.
Scripts: look.py (test, read), shorts.py, why.py, days_split.py, plain.py, who.py (fetch, read, check), a38.py, large.py, low.py (count, fetch, judge), bot_low.py. Data outside git: /root/later (later/data.py, from 2017-08).

## Run again on the mended daily files (2026-12-25)
Two faults of the shared daily table, mended in `later/exchanges.py` and `later/data.py`: tokens exchanged for another count, and five days of 2022 missing for 48 perpetuals. The figures above are the FIRST ones. The first table still gives them back exactly; the mended one gives:
| Figure | First | Now |
|---|---|---|
| Coins at a new 20-day low, own part, for their seller, bps a day: six good years, hard three | +19 (2.7), +16 (2.1) | +19 (2.7), **+13 (1.7)**; 2022 alone +26 (4.0) -> +19 (1.9) |
| Coins that HELD, own part in 5 days, hard three; 2022 | **-150 (2.2)**; -85 | **-122 (1.7)**; -26 |
| the same, six others | +97 (2.6) | +97 (2.6) |
| Held coins that had run 10 % beyond the others; the rest | -453 (2.8), -56 (0.9) | -413 (2.6), -40 (0.7) |
| Coins that FAILED, own part in 5 days, all years; hard three | +21 (0.7); +98 (1.7) | +23 (0.8); +103 (1.9) |
| The average coin sold every day, net bps, 2022, 2025 | 34.9, 16.5 | 34.7, 15.9 |
- **No verdict of the scripts changes** (a fact of its own: no; the same as A34: no; it is swing: no; a selection too: no; harder for any rule: yes). Two figures fall under 2 errors in the hard years: the held coins' fall, and the low's own part.
- Run again: `look.py read`, `plain.py`, `shorts.py`, `large.py`, `a38.py`, `low.py count`. **Not run again:** `why.py` and `who.py read` (minute prices and open contracts are not on this machine), `low.py judge` (places 51 to 100, +13.8, minute prices): its list of coins comes from the same daily table, so its 2022 may move too. `bot_low.py` and `days_split.py` read our own coins' files, not this table.
- To rerun: `LATER_DIR` = one folder with the tables of `/root/later/before` and `/root/later` joined (this note's page needs 2018 to 2020, and funding from 2020).
