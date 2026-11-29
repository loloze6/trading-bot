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
(after the measure)
