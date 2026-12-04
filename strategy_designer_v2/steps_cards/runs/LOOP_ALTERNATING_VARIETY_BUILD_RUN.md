# The research loop alternates variety and normal runs (2026-12-04; build record)

Asked by the designer's session on the operator's go (2026-12-04, topic 61: "build the alternating mechanism for idea
variety in the research loop, to try it and observe it"). Branch `loop-alternating-variety` (from
`ccr-6624e33e-aakrpv`), pinned venv `/home/user/venv`. No model call, no backtest, nothing in `trading-bot/`, no
campaign started, the sealed holdout never opened.

## Purpose, and the outcomes expected (written before the build)
Bring the kinds of idea the portfolio lacks into the loop as a test, not as a rule for every run: half the runs are
asked for those kinds, half run as today, in the same period, so their results can be compared.
| # | Outcome | Next |
|---|---|---|
| B1 | `--variety off` (the default): the dry campaign's journal byte for byte as before; `alternate`: the same journal plus `variant` (and the kinds lacked on variety runs) in the launch lines | the operator starts a campaign with `alternate` |
| B2 | a difference beyond the launch lines, or a normal run's prompt changed | fix before anything else |
Expected: B1.

## Business definitions (in `common/direction.md`, "A variety run")
- **The kinds the portfolio lacks:** the values of `idea_category.md`'s question 1 (what information the idea uses)
  and question 2 (why it should earn) that none of the strategies of the version in force has. **Level: each
  question's single values**, because they are the standard's fixed, complete lists; a combination ("price + volume")
  is an open list and can be absent while both its values are held.
- **A variety run:** a run whose brief's theme names those kinds, beside the box ("this research looks for ideas of
  these kinds, which none of the portfolio's strategies has", each with its definition from `idea_category.md`, no
  example). **A normal run:** today's note.
- **None lacking:** no part given, so the run gets today's note; its launch line still says `variant: variety` with the
  empty lists (visible).

## What was built
| Where | What |
|---|---|
| `common/target_box.py` | `lacking_kinds(v)` (from the portfolio analysis's `category_of`), `lacking_part` (the `--target-box` parts `lacking information: ...; lacking source: ...`), `parse_direction` reads them, `start` writes `lacking` and `lacking_from` in `target_box.json`, `lacking_note` in `theme_note` after the box's part |
| `orchestration/research_loop/helper/conductor.py` | `start --variety off\|alternate` (default off; `campaign.json` gets `variety` only when `alternate`); rule 12: `variant_of` by the launch count (odd = variety); a variety launch line records `variant`, `lacking`, `lacking_from` (the version in force, read at the launch); the session prompt passes the kinds to `run_brief --target-box`, the `--theme` text unchanged; `status` adds `variants` (per side: runs, merged, candidates, admitted, merges that changed, strategies added, launch days) |
| cards | `common/direction.md` (the definitions), `common/target_box.md` (one line), `orchestration/research_loop/card.md` (rule 12, the parameter, "Reading a variety campaign", the proof, the decision), topic 61 (the decision) |
| tests | `test_conductor.py`: 5 new (the alternate dry campaign; off leaves everything as before and refuses an unknown value; variety on odd launches with the kinds in the prompt, printed again identical; nothing lacking gives the normal prompt; the status per variant). `test_target_box.py`: 2 new (the kinds lacked are the standard's values no strategy holds; the note names them beside the box, definitions only, a normal run's note unchanged) |

## Results
- **The dry campaign with `--variety off`:** its journal equals `research_loop_build/dry_campaign_expected.jsonl`
  (the existing test, unchanged, passes).
- **The same dry campaign with `--variety alternate`** (`loop_alternating_variety_build/dry_campaign_alternate_expected.jsonl`):
  31 lines, as with off; **4 lines differ, the 4 launch lines, and only by the added fields**:
  | Run | Box | variant | lacking_from |
  |---|---|---|---|
  | t_r01_run | rising agitated, short | variety | v8 |
  | t_r02_run | choppy calm, short | normal | |
  | t_r03_run | choppy calm, short | variety | v9 (the version in force at its launch, after r02's merge) |
  | t_r04_run | rising agitated, short | normal | |
- **On today's portfolio (v14, 17 strategies):** information held: price, volume, calendar; lacked: trades and the
  order book, derivatives, on-chain, sentiment and news, macro and other markets. Sources held: trend, reversal,
  seasonality; lacked: carry, value, volatility, flow and liquidity, relative value between assets, event. The note a
  variety run would get on v14 was printed and read: the standard's definitions only, no idea named.
- **Tests (pinned venv):** research_loop and target_box 41 passed (34 before, 7 new); every test file that uses the
  changed code (`common`, `research_loop`, `run_brief`, `portfolio_analysis`, `loop`, `01_brief`): 131 passed. The full cards' suite: 357 passed, 1 skipped, **1 failed**:
  `night_merge`'s replay of two real commits (`2f9eae86540`, `88aaca714fb`), "refusing to merge unrelated histories":
  this clone is shallow and has no common ancestor of the two (`git merge-base` finds none). `night_merge` is not
  touched by this build; the test needs a full clone (not rerun here).

## Reading: which expected outcome
**B1.** With off, nothing changes; with alternate, only the launch lines gain the variant and, on variety runs, the
kinds lacked.

## What to watch when it runs (not built: visibility only)
- Of the lacked information, the bars hold none: the writer may write ideas step 3 cannot build (the components step
  answers "cannot build"), or ideas of a lacked source read from bars (volatility, flow and liquidity, relative value).
  Both are visible in the variety runs' files; neither is refused.
- The observation (`status`, `variants`) is read after about 12 merged runs per side, comparing only runs of the same
  period (the card, "Reading a variety campaign").

## Amendment (the designer, 2026-12-04, before any merge): only what the data can provide
**Why:** every lacked information value on v14 was absent from the data the backtest reads, so half a variety run's
theme could only give "cannot build" and spend budget. **One rule:** the kinds kept = the lacked information the data
provides, and the lacked sources one of whose needed information it provides.
- **The information the data provides** (`common/data_available.md`, new section): derived by code from the Kraken
  bar files (`target_box.available_information`): each column with a value on at least one bar, classed by the card's
  table (columns to information, `idea_category.md`'s classing rule), plus other markets when the files hold more than
  one asset; an unclassed column is reported, not guessed. Measured on 85 files, 19 coins: **price, volume, calendar,
  macro and other markets (other coins)**; the taker-buy columns are empty, so no order-book information.
- **The sources' needs** (`common/direction.md`, a table with one reason each, read by `target_box.kept_kinds`):
  carry needs derivatives, value on-chain, volatility derivatives (an instrument paying on the size of moves), flow
  and liquidity the trades and the order book, event the news; relative value between assets needs other markets.
- **The launch line records both:** `lacked` and `kept` (and `lacking_from`); the prompt gives the kept only.
- **Proof, rerun:** `--variety off`: the dry campaign's journal unchanged (the existing test passes). `alternate`: the
  dry campaign's expected journal regenerated (the 4 launch lines with `lacked`, `kept`), and **one real tick on v14
  and the real data** (`loop_alternating_variety_build/v14_launch_lines.jsonl`): lacked as above; **kept: macro and
  other markets; relative value between assets**; the variety run's command: `--target-box "rising agitated, short;
  lacking information: macro and other markets; lacking source: relative value between assets"`, the `--theme`
  unchanged. No component reads another coin today: such an idea needs the components step.
- **The night_merge replay** now skips with its reason when the clone holds no merge base of the two commits (as it
  already skipped when they are missing). Tests: research_loop + target_box 42 passed; night_merge 4 passed, 2
  skipped (that reason here).

## Not done
No campaign started (the operator's act: `conductor.py start ... --variety alternate`). Nothing merged.
