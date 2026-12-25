# Check of finding 80 (twins_step5, section 3): written before any figure of theirs or mine is read (2026-12-25)
**Claim:** of 206 books confirmed on the common record, 86 do not reach t 2 when the question is "what the bet, weighted by its size, earns beyond the coin's normal drift over the plan's horizon, new bets, the coins of one day counted as one piece of evidence". Not pooling the days makes t 1.5 to 2 times larger.

Read so far: their RUN.md; of rule.csv only key, bar, h, answer and group. Not rule.py, not one t of theirs per book.

**Books.** One name per group (first in the alphabet), "confirmed" on the common record: 206, sorted by key; 40 drawn with `random.Random(20261225).sample`. Plus the 15 of v8 and 36 of v28, whatever rule.csv holds of them.

**My measure (MAIN).** Case: a new bet (the holding period's rule, band 0.2 or the config's), on a coin with no earlier counted case still open (its horizon over): no fixed grid. Move: close to close over the plan's horizon, inside a window, the close read from the PRICE FILE (not the rounded one). Drift: the coin's mean move over the horizon, over every bar of its windows. Weight: size of the forecast. t: errors clustered by the day of entry.

**Other readings, each changing one thing**
1. each case alone (days not pooled); 2. a fixed grid of the horizon, at every start of the grid (up to 10): middle and spread; 3. neighbouring days that share the horizon taken together too (Bartlett weights over the horizon); 4. every new bet kept, with 3's errors; 5. all bets equal; 6. weight = the position really held (forecast and volatility target); 7. drift not taken out, and drift from the coin's OTHER windows only; 8. the record's rounded close, and no PEPE; 9. no horizon: the position held each day times the coin's day beyond its drift, one figure per day; 10. the complete record in place of the one with holes, where I have it (19).

**Expected:** 40 % of the 40 under 2 (16; 11 to 21 by the draw alone). MAIN within 0.4 of theirs for most; the grid moves t by some tenths; 3 LOWERS t for horizons over a day (their t is then too high, not too low); 6 raises it a little; rounding matters for PEPE holders only, under 0.2. Verdict: HOLDS if the count under 2 lies in 11 to 21 with MAIN and with at least 7 of the readings that pool days; BROKEN if MAIN gives 8 or fewer; between: say so.
**"139 plans do not pool the days":** for the 40, I read the program that computed the answer (`common/verdicts/<id>/measure.py`) and compare with their words' reading.
