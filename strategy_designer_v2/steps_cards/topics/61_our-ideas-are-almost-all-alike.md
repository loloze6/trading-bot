# Topic 61: our ideas are almost all alike

Status: open  
Where: the idea generation (step 1's brief, step 2's ideas, the research loop's theme)  
Opened: 2026-12-04, by the designer's session, from `runs/MEASURE_BOX_THEN_FIT_RUN.md` (next aspect: the idea generation)

## Question
Should the workflow bring variation of kinds of idea (`common/idea_category.md`) into its runs, and does variation help
the portfolio? (The operator, 2026-12-04: bring it in only if it helps; we saw it is missing, not that it would help.)

## Seen
- 2026-12-04 (`runs/MEASURE_HELP_BOX_KIND_FIT_RUN.md`): of the 114 candidates outside v9, 77 are "price, trend" and 104
  read price alone; the kind explains nothing of their help beyond luck on one split (adjusted R² 0.01, luck 31 %).
- 2026-12-04 (`runs/MEASURE_IDEA_KIND_HELP_RUN.md`, 17 rolling cuts 12-28):
  - the 37 not "price, trend" help v9 **less** (mean -0.060 against -0.036, 5 of 17 cuts above, luck 94 %), though less
    correlated (0.49 against 0.71); the gap is the 19 "price, reversal" ideas (-0.072). The sample could see 0.043: the
    variation the runs already make does not help;
  - the 10 that read more than price: level (+0.000; share helping 34 % against 29 %; 11 of 17 cuts); the 4 of a kind
    v9 lacks: +0.018, 14 of 17 cuts, luck 36 %. Smallest difference visible 0.073 and 0.110: **the sample cannot
    answer for real variation**;
  - distance in kind (the kind's share among v9's strategies) against help: rho +0.02, luck 82 %;
  - v9 itself: 7 of its 15 strategies read the calendar, from runs whose brief named a calendar theme (weekend,
    Monday): when a brief asks a kind, the run writes it;
  - why the runs write price-trend ideas: the brief and ideas prompts tell the writer the theory is tested on price
    and volume bars; the loop's theme names only the target box (a trend and an agitation); 125 of 156 components read
    price alone, and the calendar, derivatives, sentiment and order book components are unused.

## Why it matters
If variation helps, every run spent on another price-trend idea is a run lost; if it does not, steering by kind adds a
rule for nothing.

## Options
| Option | Gain | Risk |
|---|---|---|
| Nothing (coverage note only) | none | real variation stays untested |
| A 16-run experiment on one box: 8 runs as today, 8 whose theme names the kinds v9 lacks (about 480 USD) | answers for a large effect (about 0.08 Sharpe) | small effects stay unseen; 32 runs (about 960 USD) for 0.05 |
| The brief's theme names the kinds the portfolio lacks, as one rule (only after a "yes") | unmeasured | unusual but weak ideas (as the reversal ideas) |

Recommended: the experiment, if the operator wants the question answered; no rule before its "yes".

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Open: the operator's choice between the experiment and leaving it as a coverage note.

## Links
`runs/MEASURE_IDEA_KIND_HELP_RUN.md`, `runs/MEASURE_BOX_THEN_FIT_RUN.md`, `runs/MEASURE_HELP_BOX_KIND_FIT_RUN.md`,
`common/idea_category.md`, `common/idea_category_components.csv`.
