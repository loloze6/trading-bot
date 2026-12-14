---
line: 7.d confirmed, not profitable
backtest: 122-02_concentrated-fall-share-rebound_1d
idea tested: 122-02_concentrated-fall-share-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7697 USD
---
## Findings
- **F1:** The check failed on Calmar (0.73 against 0.75), and the deepest falls come from full-size positions on legs that had only just begun: on the explore half the regime-day book fell at most -8.2 % (window 10, 27 days, mean allocation 0.54, mean forecast 7.6), then -7.7 % (w10), -6.9 % (w14) and -6.3 % (w17); its 15 worst position-days had a median of 5 days since the 60-day high, a median distance of only -5.3 % below that high, and a median forecast of 19.1, near the cap of 20.
- **F2:** Position-days on young legs earn nothing: held days with the 60-day high 0 to 25 days back earned +9.0 bps a day (t 0.40, 80 days) while the coin itself made -1.8 bps; on legs 26 to 49 days old they earned +103.5 bps (t 2.94, 76 days), and on legs 50 to 59 days old +34.0 bps (t 1.76, 77 days).
- **F3:** When a leg is under about a week old, a high share of it in the last 3 days only says that the fall is small: on regime days with the high at most 5 days back, signal days had a next-day coin return of +21 bps (12 days) and the positions earned +4.8 bps; on older legs signal days had +61 bps (170 days) against +72 bps without a signal (t 2.43, 198 days).
- **F4:** Removing the positions held when the 60-day high was at most 5 days back lifts the explore-half book's Sharpe from 2.51 to 3.62, reduces its deepest fall from -8.1 % to -6.2 % and lifts Calmar from 13.4 to 24.1, while keeping 54 % of coin-days held against 71 %. The deepest fall is the measure that failed, and this change reduces it. This is a filter on the leg's size, not an effect of its own: the young-leg days alone lose (-65 bps without a signal, 14 days) rather than carry a gain.
- **F5:** The signal pays where the leg has a real depth: on the non-overlapping 5-day grid, signal cases 12 % to 25 % below the 60-day high rose +8.1 % (t 2.06, 10 cases). Signal cases deeper than 25 % rose only +1.1 % (t 0.36, 16 cases), against +4.8 % for non-signal cases at the same depth. By depth tercile, the shallowest third of held days earned 15.5 bps a day (t 1.06) against 62.6 bps (t 3.01) in the middle third.
- **F6:** The idea is too small for its cost as traded: per case its unusual move is +0.30 % (t 0.46, 249 days, strength 0.030) against a cost of 0.34 % per trade, 0.9 times the cost. Only a stronger case, one where the leg is deep and has run a while, carries a move several times the cost (F2, F5).

## Ideas
- `122-02.d1_concentrated-fall-of-real-size` (from F1, F3, F4, F5, F6): In a falling, agitated market, the larger the share of a coin's current leg down (from its highest close of the last 60 days) that came in its last 3 days, and the larger that leg's fall against the coin's usual 3-day swing, the more the coin rises over the next 5 days.
- `122-02.d2_burst-ending-a-long-leg` (from F1, F2, F4, F6): In a falling, agitated market, the larger the share of a coin's current leg down (from its highest close of the last 60 days) that came in its last 3 days, and the more days that leg had already run before those 3 days, the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
