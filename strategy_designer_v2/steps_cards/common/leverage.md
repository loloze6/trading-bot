# Leverage: how much the bot holds against its account, and the rule that keeps it where the operator wants it

(Shared definition. Written 2026-12-07 from the operator's leverage discussion, topic 70
(`../topics/70_structuring-leverage.md`, its measures in `../runs/f10_leverage/`). Read by: the live bot's portfolio file
(`live_preparation/03_safety_stop.md`, `03_bot_parameters.md`), the host's alerts (`live_preparation/04_hosting.md`, D7).
Builds on `sizing.md`: the max drawdown factor sets the risk; this card says how the leverage it produces is described
and bounded.)

## Business objective, one question
**How does the account grow without ever losing more than the accepted fall, while the bot keeps trading as long as its
strategies work?** Leverage is a means to that, not a goal: the operator accepts it (2026-12-07: "i am fine into using
leverage. We just need to structure it").

## The words
**1. Leverage** (of the account; changes every hour)
- **What it is:** how much the bot holds compared with the money on the account.
- **Formula:** the open positions' total value, long and short alike, ÷ the account's total.
- **Example:** 2,000 USD of positions on a 1,000 USD account: ×2. v8 on the 20 live coins: ×0.34 on average, ×2.18 at
  its worst hour.
- **A coin's own leverage:** its position's value ÷ its share of the account (account ÷ number of coins). ETH reached
  ×3.8 at most.

**2. Liquidation** (Kraken's, not ours)
- **What it is:** Kraken closing positions by itself because the account no longer covers its reserve.
- **The reserve (maintenance rate):** a share of each position, by coin, first tier: 0.5 % BTC, ETH; 1 % most coins;
  2 % LDO, SHIB; 5 % GRT. The second tier starts at 250,000 USD or more per position: only the first applies to our account.
- **Cross margin:** the whole account backs every position (Kraken's default; the bot sets nothing else). A coin is
  liquidated only when the whole account is. (The alternative, isolated margin, gives each coin its own pot.)

**3. Move to liquidation**
- **What it is:** the move against every position at once that would liquidate the account.
- **Formula:** 1 ÷ leverage − the reserve.
- **Example:** ×10 on BTC: −9.5 %; ×2: −49.5 %; v8's worst hour (×2.18): −45 %.

**4. Kraken's ceiling** (per coin)
- **What it is:** the most leverage Kraken allows to open on a coin; not the leverage used.
- **Formula:** 1 ÷ the initial rate, first tier.
- **Example:** BTC 1 %: ×100; GRT 10 %: ×10. We use about ×0.3 to ×2: the ceiling is never near, so "margin used"
  (what Kraken locks to open) is not a measure we follow.

**5. Fall** (of the account; changes every hour)
- **What it is:** how far the account is below its best value.
- **Formula:** (the account's highest value − its total now) ÷ the highest (`live_preparation/03_safety_stop.md`).
- **Example:** highest 11,200, total 8,960: fall 20 %.

**6. Accepted fall** (the operator's): 40 %. The max drawdown factor (`sizing.md`) aims at half of it, 20 %.

## What a fall can be, and the answer to each
| Cause | Comes back? | Answer |
|---|---|---|
| A bad stretch of the market (above 10 %: about twice a year) | yes: every one in 10 years, in weeks to months | keep trading |
| The strategies stopped working (the market changed) | no | stop, on the operator's judgment |
| A bug or a wrong setting (positions far too big) | no | stop at once |
| Kraken's liquidation | | far (about −98 % of the account); nothing to do |

## The outcome: the rule (decided by the operator, 2026-12-07: "go for alerts 20/30, stop 40, cap x3")
| Part | Value | What it does | Where |
|---|---|---|---|
| **Max drawdown factor** | accepted fall ÷ (2 × the worst fall measured) | sets the risk: a planned worst fall of 20 % | `sizing.md`; `size` in the portfolio file |
| **Fall alerts** | 20 % and 30 % | an email to the operator at each level crossed, another when the account is back above it; nothing is sold. 20 %: the planned worst; 30 %: beyond anything measured | `HC_FALL_ALERTS` on the host (`04_hosting.md`, D7) |
| **Safety stop** | 40 % (the accepted fall) | closes everything and waits for the operator: a pause, not an exit; a new run trades again | `stop_fall` in the portfolio file (`03_safety_stop.md`) |
| **Cap** | ×3 | keeps the positions' total at most 3 times the account, every coin scaled by the same factor; against a bug or a wrong setting | `max_leverage` in the portfolio file (`03_bot_parameters.md`) |

## How it works, every hour (the mechanisms in the bot and on the host)
1. **The targets.** The strategies decide; each coin's target is computed with the multipliers (`sizing.md`).
2. **The cap.** Before any order: leverage = Σ |target × price| ÷ the account's total. Above ×3, every coin's target is
   multiplied by the same factor (3 ÷ leverage), so the mix stays as the strategies decided; a line in `cap.csv`.
   Example: ×3.6 wanted on 1,000 USD: every coin × 0.83, positions 3,000 USD.
3. **The orders** are sent (an order Kraken refuses is sent again the next hour).
4. **The fall.** The account's total is read; the safety stop updates the highest value (`highest.json`) and writes
   the fall to `fall.json`.
5. **The stop.** At a fall of 40 %: every coin closed, the run marked stopped (`stopped.json`); it refuses to start
   again: only the operator starts a new run.
6. **The alerts** (the host, every 15 minutes): reads `fall.json`; for each level (20 %, 30 %) signals its check at
   healthchecks.io, "fail" at or above the level, "success" below; healthchecks.io emails the operator when a check
   goes down and when it comes back. Delay: at most about 15 minutes after the hour.
   A silent bot is caught by the existing liveness alert (D7), not by these.

**Why these values** (v8, hour by hour over 10 years, 20 live coins; topic 70):
| Measured | Value | The part it sets |
|---|---|---|
| Worst fall | 28 % (2017, 3 coins); 19 % or less since 2021 | alerts at 20 and 30 %; the stop at 40 % never reached |
| Falls above 10 % | 22, all back to their peak | alerts rather than an early stop or scaling down |
| Worst hour | −8.8 % | the stop, checked every hour, holds the loss near 40 + 9 % at worst |
| Leverage, worst hour | ×2.18 | the cap at ×3 never acts on the market alone |

## When each value is set again
| Value | Depends on | Set again when |
|---|---|---|
| Max drawdown factor | the accepted fall, the strategies, the coins | as in `sizing.md` |
| Alert levels | the accepted fall (half of it, then between half and all of it) | the accepted fall changes |
| Stop fall | the accepted fall | the accepted fall changes |
| Cap | the worst leverage measured at the factors | the factors change and the worst measured leverage nears the cap |

**Why this cannot leak:** every value is a fixed number of the portfolio file or the host; the cap reads the hour's
decided targets, prices and total; the fall reads the account's total after the hour's orders; none decides a position.

## What was considered and not kept (topic 70)
- **No stop:** a broken strategy would run until someone looks.
- **Scaling down as the fall deepens:** keeps trading but slows the recoveries that, in the records, always came.
- **Refusing the excess above the cap** (instead of scaling every coin alike): it favours the coins ordered first.
- **"Margin used" as a measure:** it only says how far Kraken's ceiling is, and we stay far below it.
