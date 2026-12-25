# The bot's money by year: being right, the drift, the cost (asked by the study session, 25 December 2026, 16:49 Paris)

# Written before any figure
**What it must prove or break:** "for the bot the being right held; what left is the market's rise under its longs" (`RUN.md`, point 3). **A weakness of that sentence, seen before starting:** the split there (+27 to -8 bps a dollar) took the average move of the good and of the hard years as a whole, known only afterwards. A long held through a falling year is then "bad market", not "wrong". That may be the whole finding.

**The account.** Two books: the replay (finding 82, whole records, from 2018-09) and v8 (filed weights, from 2018; chosen knowing these years). 25 coins, spot, size 1, no funding. For a coin and a day: p = the net position held at the close before (all strategies added), m = the coin's move of the day.
> gain at our cost = **(a) being right** + **(b1) drift, common market** + **(b2) drift, the coin's own** + **(i) inside the day** - **(c) our cost**
- *(b)* = p x the coin's normal drift; *(b1)* = p x the average coin's drift; *(b2)* = p x (the coin's drift less the average coin's).
- *(a)* = p x (m less the normal drift).
- *(i)* = what the record earned before cost less p x m: the trades made during the day by the hourly and 4-hour strategies. It belongs to neither; shown apart.
- *(c)*: `spread/by_coin.csv`, every strategy's trade charged.

**Three ways to say "normal", all shown:**
1. **Known at the time (THE ONE THAT DECIDES):** the average daily move of the 365 days before (90 at least), for the average coin and for the coin.
2. **The year's own average**, known afterwards: hides a loss as "market". For comparison.
3. **By the position instead of the drift** (mine, added): the bot's *usual* position in the coin, its average over the 365 days before; *(b)* = usual position x the day's move, *(a)* = (position less the usual one) x the move. It asks: did changing the position pay, whatever the market did? It needs no guess on drift.

**Read:** bps of the account a day, and bps per dollar held; by year; long and short apart; errors by months.
**The mark.** *The being right held* if, for the replay, (a) known at the time is above 0 in 2022, in 2025 and in 2026, and the three together 2 errors above 0. *It hangs on the word* if ways 1 and 2 give different answers to that. *It is broken* if (a) known at the time falls from the good years (2019, 20, 21, 23, 24) to the hard ones by more than 2 errors.
**Findings 46 and 86** (a hedge adds nothing): the hedge gives back (b1) as it came, year by year. It must be small beside (a), or change sign from year to year. Shown: net position x the average coin's real move, by year.
**Expected.** Way 1: (a) far under 0 for the longs of 2022 (the past year's drift was large: +30 bps a day), above 0 for the shorts; together about 0 in 2022, a little above in 2025, under 1 error for the three. Way 2: above 0, 2 errors. **So: it hangs on the word, and my sentence was too strong.** Way 3: above 0 in 2022, near 0 in 2025-26. v8: the same, weaker in 2025-26.
**Variants:** 3 ways x 2 books; the mark on one.
**Why this can't leak:** ways 1 and 3 read days before the day; way 2 is said to know the year. Nothing after 2026-08-31.
