# Topic 62: a strategy's warm-up includes its regime's

Status: **answered: already so** (2026-12-04, `runs/TOPIC62_WARMUP_REGIME_RUN.md`): 0 not-ready coin-days in the regime strategies' records. **Step 1** (2026-12-04, `runs/TOPIC62_STEP1_FIRST_READY_BAR_RUN.md`): the doubling is not needed as "twice": every plan is ready at `required_bars` (475 for a regime, not 950; Parked B removed the doubling's reason); values are stable once each standardised component's full window is loaded ("stable bars"; 2 × only covers it by chance). **Built** (2026-12-04, the operator's go; `runs/TOPIC62_STABLE_BARS_BUILD_RUN.md`, branch `topic62-stable-bars`, not merged): the backtest loads `stable_bars` bars instead of 2 × `required_bars`; proof passed on 3 plans; v14's 17 books rerun (operator's go), the merge through the conductor (approved branch)  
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

## Step 1: is the doubling needed? (2026-12-04, `runs/TOPIC62_STEP1_FIRST_READY_BAR_RUN.md`)
- Ready at exactly `required_bars` on 6 plans × 4 coins (475 for the 3 regime plans, not 950).
- With `required_bars` loaded, 2 of 3 books naming no regime give other forecasts (0.4 % and 7.8 % of bars): their
  `standardise` op is ready at `min_periods` but stable only at its full `window`. With "stable bars" (periods + window
  − 1; the regime's 475 for a regime book) loaded: identical on every bar.
- Decision pending (operator): replace the wrapper's 2 × `required_bars` by stable bars; plan, proof and reruns in
  the run card.

## Build (2026-12-04, `runs/TOPIC62_STABLE_BARS_BUILD_RUN.md`)
- `AdvancedStrategy.stable_bars` beside `required_bars`; the wrapper loads that many **bars** before each window
  (reaching back past a hole); step 4's coin-window check asks the same and counts bars (`PREFETCH_FACTOR` removed).
- Proof (3 plans, 25 coins, old code against new): byte-identical on every shared coin-window; +8, +89, +73
  coin-windows; 0 stopped. The 1h and 4h books checked: the rule holds (0 bars differ), except a component that reads
  its whole buffer (`RSIPullbackComponent`, the same with 2 ×).
- Rerun (operator's go, 2026-12-04): v14's 17 books' common records 6,264 -> 6,641 coin-windows; 16 verdicts unchanged;
  047-01.b1 confirmed/paying -> inconclusive/not (its 89 added windows are weaker). v14 (= v15) measured again: Sharpe
  2.173 -> 2.122 (holding 1.064), still ready. The rules would swap 2 books (Sharpe 2.125). v8's analysis rewritten.
- Live: read only (v8's instances all hold the new load); the live edit is the live branch's (3 call sites in the run card).
- Next: the other 294 common records (by shard), then the register and the portfolio again.
