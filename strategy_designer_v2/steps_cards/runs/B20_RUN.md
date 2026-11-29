# B20 (2026-11-29): is the market's state known in advance? (written before the measure)

**The operator (2026-11-29):** "Go". No model call, no engine time.

## Purpose
One question: **is there a state of the whole market, known at a day's close, that tells whether coins fall or rise
the next day, in the weak years and in the others alike?**

Why (`WEAK_YEARS_RUN.md`): a coin's own profile does not decide its next day; the kind of year does (coins named
"rising" fell 66 bps a day in 2022, coins named "falling" rose 16 to 23 bps a day in the good years). A kind of year
is known only afterwards. If a state known the day before carries the same information, strategies can be told when to
act; if it does not, the weak years are only hindsight.

## The two states, fixed before any number is read (`topics/57_review/weak_years/market_state.py`)
Both are standard, and each has one number chosen here for a reason, not from results:
| State | Definition, at the day's close | Why this one |
|---|---|---|
| **BTC's long trend** | BTC's close above or below the mean of its last 200 closes | the oldest and largest coin leads the market; 200 days is the usual long-trend length, well above a coin's 60-day profile |
| **How many coins are falling** | the share of the coins with a known profile whose own trend is "falling" (60-day return under -10 %): under a third, a third to two thirds, over two thirds | the market's state read from all the coins, with the trend the workflow already defines; thirds because half-and-half says nothing |
A coin-day (version v6's 55,782, as in the diagnosis) is in the state read at the **previous day's** close.
**Why this cannot leak:** each state uses closes up to the previous day; the return read is the day's own.

## Read
For each state: the share of coin-days; holding's mean return a day and its t (the day's mean over coins, summed by
week); the same inside the weak years (2022, 2025, 2026) and inside the other years; then by the coin's own trend
inside each state; and what the portfolio earns a day in each state.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| G1 | A state tells in advance | in its bad state holding falls (t at most -2) and in its good state it rises (t at least +2), **and the same sign holds inside the weak years and inside the other years** | the market's state is a regime the strategies lack: design how an idea may read it (a change to the bot: the operator's go) |
| G2 | The state only repeats the year | bad and good states differ over all years, but inside the weak years (or inside the others) the two states do not differ | the weak years are known only afterwards by these two states |
| G3 | No separation | no t beyond 2 | another kind of state, or none |

## Reading
(after the measure)
