# Dig 15: does a family of strategies have a memory? (asked by the design session, 24 December 22:35 Paris)

Written before any gain was opened:
- **The list, strategy by strategy:** `families.csv` (573 daily ideas): family, the rule's situation and outcome. How read and the one mechanical rule: `assign.py`. Counts: follows a move 284, buys a fall 127, sells a rise 62, weekday 40, other 36, against both ways 24. Checked on past prices only: those that buy a fall hold against the coin's last day (-0.98 of 1 in the middle), those that follow with its last 20 days (+0.83).
- **Doubtful places:** 366 to 376 (short on a strong close after a 5-day fall) are read "sells a rise", they also follow the 5-day fall; 455, 456, 464, 478 to 482, 513, 514 (long in a fallen, agitated market, with no fall of the day asked) are read "buys a fall".
- **The test, its mark and what is expected:** head of `memory.py`. One main link: last 12 months with the next year, less the year's average, years 2019 to 2024. Expected: about +0.1, error 0.25, does not pass; about 3 separate families; the split of 2025-26 as wide by luck 1 time in 5.
- **Known already, so not blind:** B11 and B12 (the split of 2025-26, on the bot's own strategies), B13 (all daily ideas together, by year).
