# The weak years' diagnosis (2026-11-29): where, inside 2022, 2025 and 2026, does the portfolio earn nothing? (written before the measure)

**The operator (2026-11-29):** "1 would be indeed diagnosis of the weak years" (the first aspect of topic 57's table:
a dead end means step back). No model call, no engine time: the portfolio's own records.

## Purpose
One question: **in the years the portfolio earns nothing, on which days and coins is the money missed or lost: in which
market profile, on which side, and was there money to take there at all?** Four nights searched "strategies in falling
markets" without this picture.

## The measure, fixed before any number is read (`topics/57_review/weak_years/diagnosis.py`)
- The portfolio: version v6 (the 11 strategies and weights of v4), each strategy on its common record (25 coins).
- **A coin-day:** one coin on one day. Its profile is the coin's own profile at the previous day's close (what a
  strategy knew when it held its position); the portfolio's return on it is the weighted sum of its strategies' returns
  on that coin that day; holding's return is the coin's close-to-close return.
- For 2022, 2025, 2026, and the other years together, by profile (six, and "not known yet"):
  1. the share of coin-days in the profile;
  2. **holding's mean return a day there** (was there a fall to sell, a rise to hold?);
  3. the portfolio's mean return a day there, and the share of coin-days it holds a position (long, short);
  4. the profile's contribution to the year's return (the sum over its coin-days of the portfolio's return, each day
     divided by the day's number of coins: the contributions add up to the year).
- Why this cannot leak: records read after the fact; a coin-day's profile uses closes up to the day before.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| D1 | The gap is where we searched | in the weak years, the coin-days named "falling" are many, holding falls there by a clear amount a day, and the portfolio is mostly out of the market there | the target was right: strategies that sell in named falls are what is missing |
| D2 | The portfolio loses elsewhere | the weak years' losses come from coin-days named "rising" or "choppy" (the long strategies caught) | the need is not a short in falls but fewer wrong longs: the search looked in the wrong place |
| D3 | The name comes late | on coin-days named "falling", holding does not fall (near zero a day, or up): the fall happened before the name | the regime's definition is at fault: no strategy can earn by selling there |
More than one can hold; the table says which share of the gap each explains.

## Reading
(2026-11-29, about 19:10 Paris; `topics/57_review/weak_years/diagnosis.csv`; version v6 on its common records, 55,782
coin-days)

**Outcome: D1 and D2 both hold, and behind them a fact none of the three named: in a weak year a coin falls whatever
its profile says, and in a good year it rises whatever its profile says.**

Holding's mean return a day (bps: hundredths of a percent), by the coin's profile at the previous close:
| Profile | 2022 | 2025 | 2026 | The other years |
|---|---|---|---|---|
| rising calm | **-65.8** | -7.1 | +63.3 | +48.8 |
| rising agitated | **-69.0** | +17.3 | **-72.7** | +42.7 |
| choppy calm | -36.4 | -4.9 | -3.8 | +11.1 |
| choppy agitated | -23.4 | -20.3 | -32.3 | +16.2 |
| falling calm | -18.8 | -13.7 | -10.3 | **+15.5** |
| falling agitated | -10.7 | -17.2 | +1.2 | **+23.0** |

What each profile adds to the portfolio's year (percentage points; in brackets, what holding the coins adds there):
| Profile | 2022 | 2025 | 2026 | The other years |
|---|---|---|---|---|
| rising (calm and agitated) | -0.5 (-34.8) | -1.2 (+3.7) | +0.2 (+2.0) | **+13.1** (+71.3) |
| choppy (calm and agitated) | -1.1 (-25.3) | -0.4 (-7.0) | -0.7 (-5.2) | +3.0 (+9.8) |
| falling calm | -0.1 (**-23.9**) | -0.1 (**-9.9**) | +0.3 (**-9.2**) | +1.8 (+4.3) |
| falling agitated | **+8.1** (-9.4) | +0.1 (**-15.6**) | +1.0 (+0.5) | +3.7 (+9.1) |
| The year | +6.9 (-107.2) | -1.4 (-29.4) | +0.7 (-11.8) | +25.1 (+135.3) |
Share of coin-days named "falling": 57 % in 2022, 45 % in 2025, 55 % in 2026; 28 % in the other years.

- **D2: the portfolio's engine stops.** In the other years the rising profiles give the portfolio 13 points a year. In
  the weak years they give about zero, because the coins named "rising" fall (2022: -66 and -69 bps a day; 2026,
  rising agitated: -73). The long strategies are not caught badly (they lose about a point): they simply stop earning.
- **D1: the money missed is in the coin-days named "falling".** They are half of a weak year, the coins fall there by
  10 to 19 bps a day, and holding loses 24 points in falling calm in 2022, 10 and 16 points in 2025. The portfolio is
  short on 53 to 66 % of the falling-calm coin-days and earns nothing there (-0.1, -0.1, +0.3). Only 2022's falling
  agitated days pay (+8.1 points: nearly all of that year).
- **Not D3 as written: the name is not late, it is not what decides.** Coins named "falling" go on falling in the weak
  years (-10 to -19 bps a day) and **rise in the other years (+15.5 and +23.0)**. Coins named "rising" rise in the
  other years and fall in 2022. The coin's own 60-day profile says little about its next day; **the kind of year the
  whole market is in says most of it.** A short in the "falling" profile earns in a weak year and loses in a good one,
  which is what four nights of ideas judged over all years kept finding: nothing confirmed.

**Step back: what does it show, and what one change would a practitioner make?** We searched for strategies inside a
profile that does not carry the information. What separates the days is a state of the whole market, slower than a
coin's 60 days, and no strategy of ours can read it: an idea reads its own coin's bars only (`common/
idea_definition.md`). The next aspect to measure is therefore the regime: **is there a state of the market, known at
the day's close (BTC's own long trend, or the share of coins falling), that tells the weak days from the good ones in
advance?** If there is, the same strategies, long and short, can be told when to act; if there is not, the weak years
are known only afterwards.
