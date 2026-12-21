# Topic 79: the final test when the coins run out

Status: closed 2026-12-21 (A: fresh dates)  
Where: `common/coins.md` ("The final draw"), `orchestration/combine/card.md` (step 12), `orchestration/forward_record`  
Opened: 2026-12-20, session A (`runs/A1220_NEXT_VERSION_RUN.md`), building v25 and its final test

## Question
With every coin of the universe in a group, how does a version get its one check on data no choice saw?

## Seen
- After the test of 2026-12-18 (ICP, CVX, QNT, MANA; `orchestration/combine/final_tests/final_ICP-CVX-QNT-MANA.json`) those
  four join the portfolio group: the universe's 39 coins are then all in a group.
- The universe's rule of 2026-11-28 (Kraken spot liquidity: median daily traded value of 12 months at least 100,000
  USD; testable on 7 of 14 check windows; a Kraken perpetual), measured to 2026-12-19 on Kraken's public candles
  (`runs/a1220_next_version/liquidity_2026-12-20.json`; the measure of 2026-11-28, `common/universe_measure_2026-11-28.csv`): **ARB and STX
  enter; ARB has under 4 years (since 2023-03-23); STX alone is eligible for a final draw** (since 2022-10-12,
  112,000 USD a day; its category undecided: platforms or infrastructure).
- A group of one coin cannot tell two versions apart; the group of four of 2026-12-18 already could not (10 of 17
  windows, luck 31 %).
- **The bot trades on Kraken Futures** (perpetuals). Read there, the same 100,000 USD bar (median daily value of the
  perpetual over 3 months, the measure of 2026-11-28, `perp_median_daily_usd_3m`) admits 7 coins with 4 years of data,
  testable and in no group: **APE, ETC, GALA** (platforms), **RAY** (finance), **SAND** (no category yet; a game
  world, like MANA: applications), **RUNE** and **STX** (platforms, finance or infrastructure: to class).
- The months after the last research window (2026-09-01 on) were read by no portfolio rule; only the per-strategy
  unseen-date test (`common/unseen_dates.md`, to 2026-11-17) ran single strategies on them. The sealed holdout is
  2027-01-01 to 2027-06-30 (`trading-bot/config/campaign_data_policy.yaml`).

## Why it matters
v8 stays live until the next version passes its own final test; without a sound test, no version can replace it.

## Options
| Option | Gain | Risk |
|---|---|---|
| **A. Fresh dates:** the versions, frozen, on the 25 portfolio coins from 2026-09-01 to the last finished day, then each month (`runs/a1220_next_version/fresh_dates_test.py`, ready, not run; its expected outcomes written: `fresh_dates_expected.md`) | every category, 25 coins, dates no rule read; it grows by itself; about 1 to 1.5 hours of engine | about 3 months today (a Sharpe's error about 2): only a large difference reads; months already read by single-strategy tests |
| **B. Liquidity read on the venue the bot trades** (the universe's rule 2 on Kraken Futures' perpetual, not spot), for the next coin draw | the rule's own reason ("an order should stay under a tenth of a typical day's trading") read where the orders go; a draw of about 3 to 4 coins (one per category among the 7) | as small as the group of 2026-12-18; spot history before the perpetual's listing still read from spot files; RUNE, SAND, STX to be classed first |
| C. STX alone | | too weak to read |

Recommended: **A now**, read month by month; **B decided for the next coin draw**. Neither is run before the
operator's choice (once read, the dates or coins are no longer fresh).

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-21 | A: when no coin is left, the final test reads the days since the last research window; it can stop a version, never choose between two | the operator ("go for fresh dates test"; "Yes") | `orchestration/combine/card.md`, "Which version trades" | B not needed now |

## Status and next
Closed. The test ran on 2026-12-21 (`runs/A1221_FILL_AND_FRESH_DATES_RUN.md`).

## Links
`runs/A1220_NEXT_VERSION_RUN.md`; `common/coins.md`; `orchestration/forward_record/card.md`;
`runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md` (the test of 2026-12-18).
