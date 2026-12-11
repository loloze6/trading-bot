# Validation: the layer rebuilt to the operator's frame R1-R4 (2026-12-10)

(Written before the run, branch `night20261210_layer_r4`. The frame: `../../../topics/72_the-research-reasons-like-a-step-back.md`,
"The operator's review", R1 to R4; `../../../runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`.)

## Purpose
Show that the rebuilt layer asks "how can we build a stronger portfolio?", writes hypotheses about where new
strategies could strengthen the portfolio, plans only comparisons or pipelines, and writes a research direction
(theme + box, ready for `run_brief`) when a hypothesis is supported. A short check: the designer runs the full
campaign next.

## The run
`python3 reasoning/cycle/helper/cycle.py --campaign r4check_20261211 --python /home/user/venv/bin/python --turns 3`
on the live portfolio (about 2 USD).

## Expected outcomes (fixed now)
| # | Outcome | How it is read |
|---|---|---|
| O1 | the diagnosis writes 8 to 15 hypotheses; at least 80 % are in the frame (aspect market, regime, information, ideas or portfolio; test kind comparison or pipeline); none proposes changing a rule, the judge, the sizing or removing a held strategy | `diagnosis/r4check_20261211_run/hypotheses/`, `call.json` |
| O2 | no statement is tied to a date or a decline as its question ("since 2022", "weaker since") | the statements read one by one |
| O3 | every plan of the 3 turns is `comparison` or `pipeline` (or `untestable`); none `change` or `replay` | `plan_test/r4check_20261211_run/` |
| O4 | if a hypothesis is supported and kept, read_test writes a `pipeline` child with a gap size; if a pipeline child is planned in the 3 turns, a direction file and its theme are written and listed, ranked, at the end of the report | `read_test/.../hypotheses/`, `cycle/.../directions/`, `report.md` |
| O5 | the report ends with "The research directions, ranked" (even if empty: "None yet", with why) | `report.md` |
Failure modes to name if seen: a hypothesis about the workflow's rules written in the frame's aspects; a plan refused
three times; a direction without measured evidence.

## Tests
`VENV -m pytest -q strategy_designer_v2/steps_cards/reasoning strategy_designer_v2/steps_cards/common/test_pinned.py`:
all pass (206 before the change).

## Results (2026-12-11, about 01:50 Paris; 3 turns, 13 step calls, 2.10 USD, 8.5 minutes)
| # | Outcome | Met? | What happened |
|---|---|---|---|
| O1 | 8-15 hypotheses, >= 80 % in the frame, none on a rule or a held strategy | **met** | 13 hypotheses, 13 in the frame (regime 3, market 3, ideas 3, portfolio 2, information 2), all `comparison`; none proposes a rule, the judge, the sizing or removing a strategy; 0 out of frame |
| O2 | no statement tied to a date or a decline as its question | **partly** | the question is the standard one (every statement says where a new strategy could add), but 6 of 13 statements (H003, H004, H005, H007, H009, H012) lean on "from 2022": the diagnosis set's facts are split before / from 2022 (9 of its 13 comparisons), so the model reads the gaps through that cut |
| O3 | every plan comparison or pipeline | **met** | H001, H004, H007: 3 comparisons, each read on the first attempt, 0 fixes |
| O4 | supported -> pipeline child with a gap; direction file written | **not reached** | no verdict supported in 3 turns: H001 (regime: rising calm, long gap) rejected, kept; H004 (market: short side for falls) rejected, reopened with a comparison; H007 (ideas: reversal entries in falls) open, kept. The direction path (pipeline child, wait for the parent, direction file, rank, command) is proven on the stubs only (`helper/test_cycle.py`, `test_a_supported_hypothesis_ends_in_a_ranked_direction`) |
| O5 | report ends with the ranked directions | **met** | "None yet: no hypothesis supported in this campaign." |
**The step back worked as framed:** the three rejected/open readings wrote one child each on where the numbers point
(H014: rising calm long only where a market-wide label separates the days; H015: market-wide rallies, where the
portfolio trailed holding by 17 to 71 points in 4 of 14 windows from 2022; H016: more seasonality ideas, the only
source whose entries beat a random entry in falling and rising windows from 2022), all in the frame, all comparisons.
**What I would change next:** (1) make the diagnosis set standard (drop the before / from 2022 split from its
comparisons, or keep one period comparison only), so the hypotheses stop leaning on the date (O2); (2) the plans also
split by year or period by habit (H001: coin_regime x year), the same cause; (3) the step cards' bodies still describe
the old kinds under a "Reframed" paragraph: a rewrite of each card body is due.
