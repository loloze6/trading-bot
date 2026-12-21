---
line: 7.d confirmed, not profitable
backtest: 138-01.e1.e2_choppy-fall-times-volume-rebound_1d
idea tested: 138-01.e1.e2_choppy-fall-times-volume-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4328 USD
---
## Findings
- **F1:** The check failed only on the falls (Calmar 0.60 against 0.75; Sharpe 0.87 and the lowest Sharpe with one window left out 0.74 both passed), and on the explore half the book's deepest fall, -14.8 %, ran 96 days of the regime across w17 and w18; w18 is one of only two losing windows (-10.2 bps a day over 121 days, the other being w4 at -8.3 bps), and in w17–w18 the held coin-days whose 5-day return was above the held median lost (136 coin-days, -7.3 bps each, sum -9.95 %) while those below it earned (157 coin-days, +53.2 bps each, sum +83.5 %).
- **F2:** The effect is graded by how far the coin has fallen over the last five days, measured in its 20-day swing: held coin-days ranked by that 5-day fall into quintiles earn 128, 50, 15, 15 and 31 bps a day for the book (the coin's next-day move 207, 118, 53, 46, 67 bps; 144 coin-days each), so most of the gain sits in signals that end a multi-day decline.
- **F3:** The prior decline is not an effect of its own: on choppy bars where the four days before the signal day fell, the coin's next day without the signal is -11 bps (582 cases, t -0.45) against +95 bps with the signal (555, t 3.13); a 5-day return under the held median without the signal is followed by -106 bps (251, t -2.81) against +119 bps with it (492, t 3.53); signals after four non-falling days earn only +22 bps (584, t 1.00).
- **F4:** Trading only the signals that follow a falling four days cuts the explore-half deepest fall from -14.0 % to -8.7 % and raises Calmar from 3.8 to 4.6, Sharpe from 1.70 to 1.94 and the lowest Sharpe with one window left out from 1.47 to 1.73, on 428 of 825 held coin-days; keeping 5-day returns under the held median gives a -9.3 % fall and Calmar 4.3, and the lowest quarter a -5.5 % fall and Calmar 5.2, whereas confining to agitated markets lowers Calmar (2.7).
- **F5:** The signals that do not follow a multi-day decline pay over two days rather than one: their coin moves +10 bps the next day (647, t 0.52) but +72.5 bps over two days (643, t 2.66), while the signals after a decline already pay +119 bps the next day and +128 bps over two; per case the one-day total move (+0.35 %) is only 1.3 times the 0.28 % cost of a trade.

## Ideas
- `138-01.e1.e2.d1_choppy-volume-fall-after-slide` (from F1, F2, F3, F4): In a choppy market, a down day on heavy volume that ends a several-day decline rises over the next day, and the rise grows with the coin's fall over the last five days measured in its 20-day swing together with the day's fall times its volume against its 20-day average.
- `138-01.e1.e2.d2_choppy-volume-fall-two-day-rebound` (from F1, F5): In a choppy market, the rise over the next two days after a down day grows with the product of the day's fall, measured in its 20-day swing, and its volume against its 20-day average.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
