# Topic 73: how a variant of a held strategy can replace it

Status: open  
Where: the portfolio's rules (`orchestration/combine/card.md`, rule 4 "unrelated"); then the reasoning layer's rule on
held strategies (`reasoning/`, R1-R4)  
Opened: 2026-12-15, by the operator ("I am more and more questioning my rule that held strategies never change ... the
fact to not change the strategy held would accumulate strategies more and more"; "keep the rule and open the combine
topic")

## Question
**When research finds a variant of a held strategy that fixes a flaw in it, how does the portfolio take the variant in
place of its parent, without choosing strategies by their result?**

## Seen
- **Rule 4 (combine):** strategies are taken in brief order (the time each was made). One enters only if its daily
  returns correlate under 0.6 with every strategy already in that shares a box with it. A variant of a held strategy
  is made later and is usually related to it (above 0.6), so **the parent stays and the variant never enters, even
  when it is better**. The order uses no result on purpose (rule 4's "Why").
- **Choosing by result was measured and rejected** (2026-12-04, combine card's decisions): leave-one-out, greedy
  removal and the Sharpe condition, chosen on windows 1-18 and judged on 19-32, did worse than the rules
  (+31.5 to +38.7 % a year at a 20 % fall against +38.3 %; a strategy's gain on one half said nothing of the other,
  rank correlation -0.07 and +0.01).
- **The research already makes related strategies that never enter** (line A31, night of 2026-12-10): 5 of the night's
  6 real and paying strategies were related to a held one (001-01, correlation 0.72 to 0.89, or 122-02.d1).
- **The why step points at held strategies' designs** (`reasoning/why/v8_run/chain.md`, 2026-12-15): v8 keeps 75 % of
  its long exposure before market falls; holding periods hold 49 % of that exposure and keep 82 % of it (018-05.b1:
  72 hours, keeps 90 %; 092-01.e1.e1.e1: 18 x 4 hours, keeps 97 %). A variant with another exit is the direct answer,
  and today it could not reach the portfolio.
- **So the reasoning layer keeps its rule** (the operator, 2026-12-15): it directs research to new strategies only, not
  to variants of held ones, until combine can admit a variant.

## Why it matters
A flaw in a held strategy can never be fixed: the portfolio only grows by unrelated additions, each diluting the
weights (rule 5: 1 ÷ the strategies in the most crowded box).

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Keep brief order (today) | no choice by result; nothing to build | a held strategy's flaw stays for good; research on variants is wasted |
| B. A variant replaces its parent when it does better on data neither was chosen on (the unseen coins or a later stretch), by a rule fixed before | flaws can be fixed; the choice is judged out of sample | a choice by result: the 2026-12-04 measures say such choices did worse out of sample; needs data not yet used |
| C. Related strategies share one place: the parent and its variants split the parent's weight | no choice by result; a variant enters | the flaw stays at part weight; more strategies to run |
| D. A variant replaces its parent when the difference is in its design, not its result: it is the parent with one element changed (exit, information read), and that element answers a need named by the why step | the choice is made by a reason given before the result | needs a definition of "one element changed"; still to be proven out of sample |

Recommended: none yet. First measure, as on 2026-12-04, whether a variant that does better on windows 1-18 also does
better on 19-32 (the register's variant families give the cases); then choose.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-15 | The reasoning layer keeps its rule (held strategies never change); this topic opened for combine | the operator | a variant would not reach the portfolio under rule 4; the layer's target stays the next brief and its box | changing the layer's rule now: research on variants would be wasted until combine admits them |

## Status and next
Open. Reopen after the reasoning layer's need and how steps are designed (the how is where variants would be
proposed). The first action is the measure above.

## Links
`orchestration/combine/card.md` (rules 4 and 5, decisions of 2026-12-04); `NEXT_STEPS.md` line A31;
`reasoning/why/v8_run/chain.md`; topic 72 (the reasoning layer).
