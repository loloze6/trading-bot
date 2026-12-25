# From a rank link to money: what in a book's past goes on earning? (asked by the study session, 25 December 2026, 16:05 Paris)
Shown nowhere else before the checker has read the sample himself (checker C is told no figure).

# Written before any figure of mine is read
**Known before** (premium session, `twins_step5/later/RUN.md`, read once at 16:03): on every book ever judged, the net Sharpe to the end of 2021 ranks the net Sharpe after: +0.59 (0.22); before costs +0.51 (0.26); cost and long side out +0.57 (0.13). "Confirmed" at the end of 2021: -0.29 of Sharpe (0.29). One later period, so one market.

**The books.** The 86 drawn at random that can be read, each standing for 1,705 / 86 = 20 books; the 250 recorded, each for itself. *Every book* = both with these weights (they weigh like about 110 equal books); it is the reading. The drawn alone and the recorded alone stand beside. 25 common coins, spot, our costs (`spread/by_coin.csv`, before 2022 as 2022), no funding: as in the premium session's table, which is given back first (link +0.59) or I stop.
**Words.** *Sharpe to a date:* net, all days from 2016 to that date, 250 days or more. *Equal swing:* each book divided by its own swing to the date, so known then. *Group's gain:* the weighted average of its books, day by day. *Error:* the larger of families of ideas drawn again and months drawn again; by year, of the group's days.

**1. By date.** Sharpe to the end of 2019, 20, 21, 22, 23, 24, 25 against (a) the next year alone, (b) all that follows. Seven next years, 2020 to 2026. **Mark: the average of the seven next-year links is 2.6 errors above 0 = it lasts; and 2025 and 2026 each above 0, together 2 errors = it held in the years that hurt.** One year alone proves nothing.
**2. In money.** At the end of each year the books are cut in three equal parts by Sharpe to date (weights counted), held one year, 2020 to 2026. Bps a day at equal money, and points a year at equal swing (1 % a day). **Mark: the top third pays if it is above 0 in 2022, 2025 and 2026, each, and the three together by 2 errors.** If only top less bottom is 2 errors above 0, the link says who loses, not who earns. Beside: the same cut made once, at the end of 2021; and the market taken out (b read on the days before the date).
**3. Why.** End of 2021 against all after (the reading above). Taken out of both ranks, one at a time then one after the other, in this order: how often it trades (share of the coin-days with a trade); how many coins it holds at once (on days it holds any); daily or shorter bars; how evenly it earned (share of its best 10 days in the sum of its days of gain); the kind of idea (*follows or opposes*: the sign of the position times the coin's past 10 days, averaged over the coin-days held). Then, last, the plan's own t. What remains after each. **"It is this" if what remains falls under half of the link.**
**4. Paying, confirmed.** The 86 drawn, end of 2021. *Confirmed:* step 5's answer as made by the premium session on windows ended by then. *Paying:* step 6's five measures (engine's costs, days of the idea's regime) on the 25 coins to the end of 2021; checked first on all years against the answer step 6 itself gave (90 of 100 the same or more, else no reading). Four groups: both, paying only, confirmed only, neither. **Paying only less both, net Sharpe after: the door is closed on good books if it is within 1 error of 0 or above, AND paying only is above neither by 2 errors.** Then how many books, how much. How many plans would settle it: to bring its error to 0.15 of Sharpe.

**Variants counted:** 7 + 7 links (one average is the mark), 3 groups in 2 measures (one mark), 5 + 1 things taken out, 1 comparison in question 4.
**Expected.** (1) average of the seven +0.25 to +0.35, 2 to 3 errors; 2025 +0.2, 2026 +0.1, not told. (2) the top third is above 0 in 2023, 2024 and near 0 in 2022, 2025, 2026: does not pay by the mark; bottom third under 0 nearly each year; top less bottom 2 errors: **it says mostly who loses.** (3) evenness takes the most, a third of the link; the kind of idea next; none takes half. (4) both: about 10 books, paying only: 15 to 20; no difference shown, error 0.35 or more; 400 to 600 plans to settle.
**Limits known before.** Ideas written by people and models who knew 2016 to 2026; costs before 2022 guessed; the seven dates share their past; 25 coins that survived.
**Why this can't leak:** each cut, swing and Sharpe uses days up to its date; nothing after 2026-08-31.

# What came (25 December, 16:45 Paris; `prep.py`, `read.py`, `tables/lasting.json`, `by_year.csv`)
**The past Sharpe lasts, but it has not paid in the hard years. The link is there when the market rises and gone when it does not; the third of the books with the best past lost in 2022 and made nothing in 2025 and 2026. What is steady, once the market is out, is small, and says mostly who loses.**
Checks first: the link given back, +0.59 (0.22); later Sharpe of the 336 books within 0.02 of the premium session's but one; to 2021, 11 differ by more (0.36 at most; not looked at, most likely recorded books whose holes were filled apart). "Paying" on all years: the same answer as step 6 for 99 plans of 100.

## 1. By date (link of ranks with the next year alone)
| | 2020 | 2021 | **2022** | 2023 | 2024 | **2025** | **2026** | Average |
|---|---|---|---|---|---|---|---|---|
| **Every book** (error 0.12 to 0.27) | +0.62 | +0.62 | **-0.37** | +0.64 | +0.61 | **+0.03** | **+0.14** | **+0.33 (0.08)** |
| Drawn alone | +0.59 | +0.61 | -0.33 | +0.66 | +0.57 | +0.05 | +0.12 | +0.32 (0.07) |
| Recorded alone | +0.42 | +0.30 | -0.56 | +0.23 | +0.60 | -0.02 | +0.32 | +0.18 (0.09) |
| Average coin in the year (its days added, %) | +146 | +225 | -109 | +100 | +96 | -29 | -12 | |

With all that follows, from the end of 2019 to 2025: +0.68, 0.71, 0.59, 0.70, 0.55, 0.07, 0.14.
- **It lasts: yes, by the mark** (4 errors). **It held in the years that hurt: no** (2025 and 2026 together +0.08, error 0.17).
- **Why:** the four links of +0.6 are the four years of rise, the one under 0 is the fall. A good past Sharpe is in good part being long (link of the two 0.50 to 0.65 at each date) in a market that had risen.

## 2. In money (every book, cut in three each year; bps a day at equal money, error)
| | Top third | Middle | Bottom | Top less bottom |
|---|---|---|---|---|
| 2020-26 | +6.2 (2.4) | +1.5 (0.5) | -4.1 (3.0) | +10.3 (3.2) |
| 2022 | -6.4 (3.7) | -0.3 (0.9) | -3.8 (2.5) | -2.6 (5.1) |
| 2025 | -1.7 (2.7) | -0.1 (0.8) | -2.3 (1.4) | +0.6 (3.5) |
| 2026 | -0.8 (5.1) | -0.3 (0.9) | -2.3 (2.0) | +1.5 (6.6) |
| **The three hard years** | **-3.3 (2.2)** | -0.2 (0.4) | -2.9 (1.9) | -0.4 (2.9) |
| The same, points a year at equal swing | -5.2 (4.5) | +1.5 (2.6) | -6.7 (4.4) | +1.5 (6.6) |
| The same, market out | +0.7 (2.0) | +3.9 (2.4) | -8.3 (3.9) | +9.0 (3.9) |

- **The top third does not pay by the mark:** under 0 in each of the three hard years. Cut once at the end of 2021: the same (-3.2 (2.3)).
- **In the hard years it does not even say who loses, until the market is taken out.** Then it does (+9.0 points a year, 2.3 errors), and nearly all of it is the bottom third losing.
- Among the recorded books (kept on all years) the thirds hardly differ: +4.9 bps (2.3) over all years, -1.0 (1.7) in the hard ones.

## 3. Why: what is in the past Sharpe that the t is not? (end of 2021 to all after; +0.59)
| Taken out | Its link with the past Sharpe | with what follows | Left, it alone out | Left, with those above out |
|---|---|---|---|---|
| How often it trades | 0.18 | -0.09 | 0.62 | 0.62 |
| Coins held at once | 0.31 | +0.05 | 0.60 | 0.59 |
| Daily or shorter bars | -0.01 | -0.26 | 0.61 | 0.60 |
| How evenly it earned | -0.36 | -0.02 | 0.62 | 0.53 |
| Follows or opposes the past 10 days | 0.34 | +0.29 | 0.55 | 0.49 |
| The plan's own t | 0.20 | +0.15 | 0.58 | **0.48 (0.23)** |

- **It is none of these:** all six together take a fifth of it. The t adds nothing once the Sharpe is known (+0.15 to +0.05 (0.09)); the two hardly measure the same thing (0.20).
- **Seen after** (`after.py`, not written before): **with the market out the link is +0.31 (0.05), above 0 in all seven years, +0.30 (0.08) in the hard three and +0.28 (0.09) in 2025-26.** So two things add up: a large one that turns with the market, a small one that stays.
- **A third of the small one is costs:** before costs +0.20 (0.05), and in 2022, 2025, 2026 +0.15, -0.01, +0.20. In the hard years the bottom third makes +1.3 bps before costs, the top -2.3. What is left (+0.2) has no name yet.
- Among the books whose past Sharpe is above 0, the only ones one would hold, the hard years give -0.43, -0.27, -0.07 as they are, and +0.19, -0.05, +0.19 market out: it hardly ranks the good ones among themselves then.
- Warning as in `fall_months/`: one b for all days rewards a long book that stands aside in falls. So "market out" is a reading, not a gain one could have had.

## 4. Paying, confirmed (the 86 drawn, end of 2021)
| | Books (families) | Past Sharpe | Later Sharpe | 2022, 23, 24, 25, 26 | Later, bps a day |
|---|---|---|---|---|---|
| Both | **4** (4) | 1.66 | +0.59 | -1.29, 1.78, 1.97, -0.58, 0.37 | +4.0 |
| **Paying only** | **17** (16) | 1.20 | **+0.36** | -0.31, 0.81, 0.97, -0.18, -0.05 | +1.8 |
| Confirmed only | 17 (14) | 0.35 | -0.42 | -1.07, -0.42, 0.41, -0.31, -0.48 | -1.4 |
| Neither | 48 (41) | 0.16 | -0.04 | -0.13, -0.07, 0.03, -0.03, -0.06 | -1.6 |

- **What tells the groups apart is paying: +0.54 of Sharpe (0.20), 2.7 errors.** "Confirmed" adds nothing seen: -0.29 (0.28).
- **Does "confirmed" close the door on good books? NOT TOLD.** Paying only less both: -0.23, error 0.30 by months, 0.46 by the count of books. By the letter of my mark it sits on the edge (within one error; +0.40 (0.20) above neither, 2.0 errors), but with 4 books on one side I do not count it.
- What the door would hold back if it does: 17 of 86, about 340 plans of the 1,705; 16 of the 17 above 0 after 2021. **In the hard years, 8 of the 17:** they earn when the market rises, like the rest.
- Paying is nearly the past Sharpe again: 16 of the 21 paying books are in its top third (later +0.45; the 13 others of that third +0.34).
- **To settle it:** about 800 readable plans for an error of 0.15 by the count, so 930 made: 17 minutes each on average (100 timed), **about 270 hours of one run at a time.** And it would not be enough: the error by months, 0.30, does not shrink with more plans. **I do not advise it.** Only new months, or other markets, can.

## Against what I expected
Right: the average of the seven (+0.33); 2025 and 2026 not told; the top third does not pay in the hard years. Wrong: evenness takes nothing alone, nor does any other thing; "both" is 4 books, not 10; and I had not written the main thing, that the link turns with the market.
**Variants read:** those written before; five looks after (link by year market out; bottom third before costs; books above 0 only; power; what the steady part is made of).
**Limits:** seven years, three hard ones; costs before 2022 guessed, no funding; ideas written by people and models who knew these years; the drawn half carries nearly all the weight; the 14 drawn plans that bet too rarely before 2022 are out.

## Facts for the register
| Fact | Size and error | Years, books | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **The past Sharpe ranks the next year when the market rises, not when it does not** | links 2020 to 2026: +0.62, +0.62, -0.37, +0.64, +0.61, +0.03, +0.14; average +0.33 (0.08) | 336 books standing for all 1,955 ever judged | measured: a good past is in good part long (0.50 to 0.65) | hard years | judge it on hard years apart; do not lean on it for them | `lasting/` |
| **The best third by past Sharpe has not paid in the hard years** | 2022, 2025, 2026: -3.3 bps a day (2.2), under 0 in each; +6.2 (2.4) over 2020-26 | the same | as above | - | no rule "take the best past" repairs 2025-26 | `lasting/tables/by_year.csv` |
| **Market out, a small link stays in every year** | +0.31 (0.05), 2025-26 +0.28 (0.09); before costs +0.20 (0.05) | the same; seen after | a third is costs; the rest has no name | mostly who loses | leave out the worst third, not choose the best | `lasting/tables/after.json` |
| Trading, coins held, bar, evenness, kind of idea and the t do not explain it | all out, +0.48 of +0.59 | end of 2021 | measured | - | nothing to add beside the past Sharpe | `lasting/` |
| **Of our two doors, paying picks, "confirmed" is not seen to** | paying +0.54 (0.20); confirmed -0.29 (0.28) | 86 drawn, 2022-26 | paying is nearly the past Sharpe | of the 17 paying only, 8 above 0 in the hard years | whether "confirmed" keeps good books out: not told, 4 books in both | `lasting/tables/drawn_2021.csv` |

## Next question
**Is there anything that earned in the hard years, among ALL that was ever judged, beyond luck?** Here the middle third with the market out gives +3.9 points a year (2.4) in the three hard years, the only group there with a sign. Before any new dig on how to choose: of the 1,955 books (by the 86 and 250), is the count that earned in 2022 AND in 2025-26 larger than chance gives? If not, no way of choosing among these ideas can repair the hard years, and the ideas themselves are what must change.

# Question 5: could it have been money, the market taken out as one could have done it? (asked after the first four were read; written before any figure of it, 25 December, 17:30 Paris)
**Read first.** Finding 35: choosing ideas with the market's part taken out gave no more than the error (1.62 against 1.44), among ideas *held bare*. Finding 46: a hedge of the *bot* moves its gain from rising months to falling ones, makes none. **In what this differs:** the choice and the hedge together (35 chose and did not hedge, 46 hedged and did not choose); and on every idea ever judged, refused ones in, where the link was seen (both others were on ideas kept because they passed). So it is run, once.
**Already seen, said here:** with the average coin taken out and b read on the past, the top third made +0.7 points a year (2.0) in the hard years, +7.9 (2.6) over 2020-26 (`tables/by_year.csv`). The average coin cannot be traded in one order; BTC and ETH can. So this is not blind.
**The one form.**
- *Market:* half BTC, half ETH, Kraken's spot closes. *b of a book:* slope of its net day on the market's day, all days to 31 December of the year before (250 or more).
- *Choice:* Sharpe, to that date, of the book's net day less b times the market's. Top third by the weights, for the year.
- *Held:* each book at the size that gave 1 % a day of swing to the date (equal swing), the group its weighted average. **Hedge: minus the weighted average of its books' b at those sizes**, half in each, fixed for the year, brought back to size each day.
- *Hedge's cost:* 5.35 bps on what is traded: the size when it changes at the new year, and each day the size times the market's move. Funding apart, from Kraken's own rates where they exist.
- *Beside:* the same third without the hedge; all books hedged alike; the drawn alone.
- *Gain a dollar:* the group's gain over the money it holds (books' positions in absolute value, plus the hedge), bps a dollar a day.
**Marks.** It is money if the hedged top third is (i) above 0 in 2022, in 2025 and in 2026, each, (ii) the three together 2 errors above 0, (iii) better than all books hedged by 2 errors over 2020-26. All three asked. If (iii) alone: the choice is real but has not paid when it was needed.
**Expected.** The hedge lifts 2022 by 5 to 10 points and takes as much from 2023-24; hard years +1 (2.5), 2025 or 2026 under 0: (i) and (ii) missed. (iii) met, 2 to 3 errors, by the losers left out. Gain a dollar under 2 bps a day after costs.
**Variants:** 1. **Why this can't leak:** b, sizes and choice read days to 31 December of the year before; nothing after 2026-08-31.

## Question 5: what came (25 December, 17:50 Paris; `hedge.py`, `tables/hedge.json`, `hedge_by_year.csv`)
**Not money when it was needed. The choice is real (3.6 errors over keeping them all); the hedge adds nothing; the hard years stay at 0.** Points a year, books at 1 % a day of swing each, after costs (error):

| Every book | 2022 | 2025 | 2026 | **The three** | 2023 | 2024 | 2020-26 | Sharpe |
|---|---|---|---|---|---|---|---|---|
| **Top third, hedged** | +3.5 (6.0) | **-0.2 (4.9)** | +2.8 (5.0) | **+1.9 (3.2)** | +7.1 (5.9) | +13.1 (9.3) | +8.5 (2.7) | 1.12 |
| The same, bare | +0.3 (4.7) | -0.0 (4.8) | +2.4 (4.4) | +0.7 (2.7) | +9.2 (6.4) | +15.1 (10.2) | +9.8 (2.9) | 1.29 |
| All books, hedged | -2.3 (3.0) | -2.4 (2.8) | -1.7 (4.1) | -2.2 (1.9) | +0.2 (3.9) | +5.4 (5.7) | +2.9 (1.8) | 0.64 |
| What the hedge adds to the top | +3.2 (2.7) | -0.2 (1.4) | +0.3 (2.0) | +1.2 (1.3) | -2.0 (1.2) | -2.0 (1.6) | -1.4 (0.8) | |
| **What the choice adds (top less all, hedged)** | +5.8 (3.7) | +2.1 (3.2) | +4.5 (2.8) | +4.1 (2.0) | +7.0 (3.0) | +7.6 (4.6) | **+5.6 (1.6)** | |

**Marks:** (i) each hard year above 0: missed, by 2025 (-0.2); (ii) the three together: 0.6 error, 2 asked: missed; (iii) better than all: 3.6 errors: met. *As written: the choice is real but has not paid when it was needed.* The drawn alone: +5.2, +1.4, +3.6 in the hard years, together +3.4 (3.2), 1.05 errors: the same answer.
- **The hedge is finding 46 again:** it takes 1.4 points a year (0.8), gives in 2022, takes in 2020-21 and 2023-24. It is small (0.02 to 0.04 of the account) because the chosen books lean little on the market: their link with BTC and ETH is 0.21 bare, -0.05 hedged; all books 0.59 and 0.12. Its funding is under 0.1 point a year.
- **What is new is on the side of the choice.** The Sharpe less the market's part chooses books that lean less on the market: bare, their hard years are +0.7 (2.7), where the third by plain Sharpe made -5.2 (4.5) in question 2; over 2020-26 +9.8 (2.9) against +13.9 (5.0). It loses less and earns less. That difference was not tested, and finding 35 found none beyond its error among kept ideas.
- **Gain a dollar held:** top hedged 13 bps a day over 2020-26, **2.7 in the hard years** (5.5, -0.3, 3.4); all books 4.3 and -3.2. The top holds 0.18 of an account on average: the second factor is small too.
- **To tell +1.9 a year from 0** with an error of 3.2 on 2.7 hard years: about 11 times as many (2 errors), 30 hard years.

**Against what I expected.** Right: (i) and (ii) missed, (iii) met; hard years +1 written, +1.9 found; a loss in 2025. Wrong: the hedge lifted 2022 by 3 points, not 5 to 10; the gain a dollar is above the 2 bps I wrote.
**Limits:** not blind (the market-out thirds were read before with the average coin); every strategy's trade charged, none netted; ideas written knowing these years; a book that seldom trades gets a large size (95 in 100 are at 4.4 times or less, one at 26).
**Variants:** 1.

| Fact for the register | Size and error | Years, books | Why | Where it stops | What it can serve | File |
|---|---|---|---|---|---|---|
| **Choosing by the past Sharpe less the market's part beats keeping every idea, but earns nothing in the hard years** | less all, hedged: +5.6 points a year (1.6); hard years by itself +1.9 (3.2) | 336 books for 1,955, 2020-26 | measured: it leaves out those that lose after costs and those that are only the market | 2025 -0.2 | a floor for ideas, not an engine | `lasting/tables/hedge_by_year.csv` |
| **A BTC and ETH hedge on chosen books adds nothing** | -1.4 points a year (0.8); 2022 +3.2 (2.7) | the same | the chosen lean little on the market | third time: findings 46, `fall_months/` | closes the hedge | `lasting/tables/hedge.json` |

The next question proposed above stands: do more books earn in 2022 AND in 2025-26 than chance gives?
