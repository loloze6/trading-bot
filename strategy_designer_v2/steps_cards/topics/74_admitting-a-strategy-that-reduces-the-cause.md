# Topic 74: admitting a strategy that reduces the portfolio's cause of loss

Status: open  
Where: the portfolio's rules (`orchestration/combine/card.md`, rules 2 and 4)  
Opened: 2026-12-16, by the designer, from the operator's review of the night (`runs/REASONING_E2E_NIGHT_RUN.md`): the
judge answers only "does this idea reduce the cause the reasoning found?"; making the portfolio stronger is portfolio
creation's question, "IF portfolio creation is taking correctly the strategy" (the operator).

## Question
**Can the portfolio's rules admit a strategy whose role is to reduce the portfolio's loss in its worst falls, when it
costs a little the rest of the time?**

## Seen
- Rule 2: a strategy shown to lose in one of its boxes (t at most -2) is not admitted. A hedge earns in the falls and
  may lose in its box the rest of the time.
- Rule 4: a strategy related to a held one (correlation above 0.6 on the days of a shared box) is not admitted.
- 2026-12-02 (combine card, decisions): asking step 6 on the common record dropped v7's working shorts (confirmed, not
  profitable alone) and weakened the falling windows.
- The night of 2026-12-16: the short run's 26 ideas all failed step 6's same five standalone checks.

## Why it matters
The judge can say "this idea reduces the cause" and the portfolio still refuse it; the reasoning layer's direction
would then never reach the portfolio.

## Options
To be written when the judge (the reasoning layer's step) is built and has its first answers.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Open; reopen with the judge's first candidates.

## Links
`orchestration/combine/card.md`; topic 72; topic 73; `runs/REASONING_E2E_NIGHT_RUN.md`.
