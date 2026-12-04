# Topic 62 step 1: is the wrapper's doubled warm-up needed? (2026-12-04; purpose and outcomes written before the measure)

## Purpose
Topic 62's run (`TOPIC62_WARMUP_REGIME_RUN.md`, finding 4) found that the wrapper loads 2 × `required_bars` before
each window, so a strategy naming the agitation waits 950 days instead of its regime's 475, and 89 of 391 coin-windows
are lost. The operator's go (2026-12-04, read only, nothing changed in `trading-bot/`): is the doubling needed?
1. why the launcher doubles (its history); 2. the first bar at which the bot's strategy is ready, measured with the
bot's own code from a coin's first bar; 3. whether a value at a window's first bar depends on how much history was
loaded beyond the need; 4. one conclusion.

## Expected outcomes (before measuring)
- **o1, needed**: the strategy is first ready after about 2 × `required_bars` (as the launcher's note says), or values
  at a window's first bar change with the extra history; keep the doubling, explain it in topic 62.
- **o2, not needed**: ready at `required_bars` and values identical with `required_bars` or 2 × loaded; build plan
  for the operator's go (load `required_bars` once), proof by rerun.
- **o3, needed for some components only**: ready at `required_bars`, but some component kinds (an average with no
  end, a state held from bar to bar such as the regime's "held 20 days") give other values with more history; a rule
  per component kind.
