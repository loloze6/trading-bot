# Topic 62: a strategy's warm-up includes its regime's

Status: **answered: already so** (2026-12-04, `runs/TOPIC62_WARMUP_REGIME_RUN.md`): 0 not-ready coin-days in the regime strategies' records; nothing to remove. Open for the operator: the warm-up is twice the regime's need (950 days, not 475), 89 of 391 coin-windows lost  
Where: the backtest's windows (`trading-bot/backtest/`, shared code), step 6's counted days, the portfolio's measures,
the live bot (stage 2: an instance refuses to start when it is not warmed)  
Opened: 2026-12-04, by the operator: "each strategy has its own warm-up; could the warm-up of a strategy be the max
between the strategy's and the regime's?"

## Question
**Is a strategy that names a regime warmed up only when both its components and its regime can read the coin, so
that the days before are not counted as days it chose to stay out?**

## Seen
- A strategy's own warm-up is the history its components need; the backtest loads it before each window
  (up to 950 days for some strategies).
- The regime needs 475 days of the coin's own history (the agitation; 220 for the trend; `regime.history_bars`).
  Before that, a strategy written for a regime holds no position ("regime not ready", `common/regime.md`).
- On v8, "regime not ready" coin-days hold 32.9 of 211.6 points (earned by the books that name no regime); live, the
  25 coins all have more than 475 days of history (`runs/NIGHT_READINGS_A25_B28_RUN.md`).
- Not yet checked: whether those not-ready days are counted in a regime strategy's step 6 measures as flat days
  (which would dilute its averages), and how the backtest treats a window whose warm-up history is short.

## The proposal (the operator's), one rule
A strategy's warm-up = the larger of its components' warm-up and, when it names a regime, the regime's history need.
Days before it are not the strategy's days (not counted in its measures), as the components' warm-up days are not.

## To measure before deciding
How many coin-days it removes per regime strategy; the change in their step 5 and step 6 results and in the
portfolio's measures; whether any verdict or admission changes. Shared code: a proof on fixed inputs before any merge.

## Links
`common/regime.md`, `common/contribution.md`, `live_preparation/02_bot_portfolio.md` (warm-up), next steps A25.
