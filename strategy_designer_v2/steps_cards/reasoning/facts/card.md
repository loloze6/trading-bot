# Step card: the facts (folder `facts/`; a description for the operator, read by no other step)

(Sections of `../../HOW_WE_DESIGN_A_CARD.md`, adapted: no model call. Decided with the operator, 2026-12-14: the layer
goes fact → why → need → how, each a step of its own (the how is now the direction, `../direction/`). It replaces the earlier `../diagnosis/`.)

## 1. Business objective, one question
**When the portfolio loses money, what exactly happened?** Observed data only, no explanation. The why
(`../why/`) reads none of these files: it reads the engine's full records, on the same explore half and frame.

## 2. Input
- A portfolio file (default the live `trading-bot/portfolios/v8_24coins/portfolio.json`).
- **The portfolio as it is really traded and sized** (the sizing's frame: its books on the common records' 25 coins, `common_record_coins()`, at
  the coin factors and the correlation factor), read with this step's own `observations` (the sizing's own
  code); the coins' daily closes; each strategy's kind of idea (`compare.sources_of`); the whole market's state
  (`compare.market_regime_prev`).
- **The explore half only: 2016-01-01 to 2021-12-31** (`common/data_use.md`). Why: the why, the need and the direction lead to research
  runs that create and test strategies; the research confirms on the check half (2022 on) and the final test uses the
  final coins. Observing those would let the research "confirm" what we picked there. So the layer observes what the
  research's analysts observe: the explore half, never the check half, never the final coins.

## 3. Output
```
reasoning/facts/C_run/days.csv     one row per day of the explore half: the portfolio's points, losing or not, its
                                   episode (peak, depth, the day's place in it), the whole market's state, and
                                   what the coins did that day
reasoning/facts/C_run/facts.json   the summaries below, with every count
reasoning/facts/C_run/facts.md     the same, as tables for a reader
```

## 4. What a fact is (the logic)
**The cases:** every losing day (the portfolio's day below zero), each placed in its **episode**: the fall it belongs
to, from the portfolio's last high to its recovery (a standard drawdown episode). The 5 deepest episodes are shown
beside: they cost the most, but they are too few alone (3 of them in 2016-2017, on 3 coins). **Normal days** (not
losing) are observed the same way, for comparison.
**What is recorded, losing days against normal days:**
| Fact | What is measured |
|---|---|
| **When** | each episode's depth, length (days from the high to the low) and losing days; the loss in the early, middle and late third of each episode (thirds of its own length: no fixed number of days) |
| **Where** | the coin's market type at the previous close; the whole market's state at the previous close |
| **Who** | each held strategy's points, its kind of idea, its side |
| **What the market did** | the coins' mean return; the share of coins falling; how far apart the coins' returns were (their spread); how big the coins' moves were against their usual size; the share of coin-days whose market type changed since the episode began |
**Gaps, counted, never hidden:** the coin-days with no market type (the coin too young to be labelled); the coins
present each year.

## 5. The fields
- **`days.csv`**: for the operator's checks (it can recount any fact). Without it: summaries nobody
  can recount.
- **The summaries** (coverage, episodes, where, who, kind, what the market did, when within an episode, the 5 deepest
  episodes): for the operator. Without them: a reader reads raw rows and picks what he likes.

## 6. Storage and naming
`C_run/` per campaign and portfolio; small files only (a day per row, summaries); the coin-day rows stay in memory.

## 7. The AI
None: code only.

## 8. Quality criteria
Each day's pieces add up to the portfolio's day (checked in code); the losing days counted equal the days below zero;
one episode recomputed by hand agrees; the same input gives the same files; no final coin and no day after 2021-12-31.

## 9. Fixed inputs
v8 (`../../runs/reasoning_layer_v2_test/portfolios/v8_24coins.json`).

## 11. Who judges the output
The operator.

## 12. Done when
Tests pass (`helper/test_facts.py`); the run on v8 meets `validation/expected.md` (`validation/reading.md`).

## 14. What this step does not do
It explains nothing (the why), proposes nothing (the need, the direction), and reads no day after 2021 and no final coin.
