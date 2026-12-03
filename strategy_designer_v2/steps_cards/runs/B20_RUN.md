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
(2026-11-29, about 19:50 Paris; `topics/57_review/weak_years/market_state.csv`)

**Outcome: G2. Neither state tells a weak day in advance.** Each state has a good side that is real; neither has a bad
side where coins fall.

Holding's mean return a day (bps), and its t:
| State at the previous close | Coin-days | All years | Inside the weak years | Inside the other years |
|---|---|---|---|---|
| BTC above its 200-day mean | 57 % | **+19.9 (t +3.79)** | -9.7 (t -0.46) | +28.3 (t +4.10) |
| BTC below its 200-day mean | 43 % | +6.1 (t +0.57) | -15.6 (t -1.28) | +41.0 (t +1.59) |
| Under a third of the coins falling | 50 % | **+27.4 (t +4.09)** | -6.2 (t -0.53) | +39.4 (t +4.41) |
| A third to two thirds falling | 18 % | +10.5 (t +0.51) | -42.9 (t -1.51) | +41.3 (t +1.88) |
| Over two thirds falling | 32 % | -4.6 (t -0.03) | -8.9 (t -0.49) | +1.9 (t +0.28) |

- **The good states are real** (coins rise 20 to 27 bps a day, t about 4): when the market is healthy, holding pays.
  The portfolio already earns there (4.3 and 5.5 bps a day).
- **The bad states are not falls: they are a coin toss with large swings** (+6.1 and -4.6 bps a day, t under 1). After
  BTC is under its long trend, or most coins are falling, the next day is as often a sharp rebound as a further fall.
  Selling there earns nothing on average: the same thing the mirror test showed (in a fall, lows rebound).
- **Inside the weak years the coins fall in every state; inside the other years they rise in every state.** The state
  does not carry what the year carries. 2025 is the clearest case: BTC was above its long trend on 73 % of its
  coin-days, and the coins lost 29 points.
- **One cell stands out, seen after the fact** (12 cells read; not a result): a coin whose own trend is falling
  **while BTC is above its long trend** goes on falling (-13.2 bps a day on 6,411 coin-days), where a falling coin in a
  weak market rebounds (+8.0). A coin weak in a healthy market, against a coin weak with everyone.

**Step back: what does it show, and what one change would a practitioner make?** By these two standard states, a weak
day is not known the day before: what the weak years have in common is not a state one can read at the close, it is
that the healthy state does not come. So the question changes shape once more. Not "what earns when the market
falls" (nothing we can name in advance does), but two narrower ones: (1) **the coin that is weak while the market is
healthy**, which the last bullet points to and no idea of ours can express (an idea reads its own coin only); (2)
**what our ideas are made of**: the operator's two aspects, the idea's category and its logical path, which no
measure has looked at yet. Proposed next: the census of what the ideas watch and how they were reasoned.
