# A17 (2026-11-29): is a strategy a candidate by what it does on the common data? (written before the measure)

**The operator (2026-11-29):** "Go for 1 as well yes" (measure what the 26 strategies would do to the portfolio). No
model call, no engine time: the common records exist.

## Purpose
One question: **should the portfolio's candidates be chosen by each strategy's common record (the 25 coins), in place
of step 6's answer on its own run's coins?**

Why: step 6's answer on a strategy's own run is given on few coins (the six old coins for 111 of A2's 143 books) and
it errs both ways when the strategy is measured on the 25 coins:
- of the 143 books that failed Calmar alone on their own coins, **26 are confirmed and profitable on the 25 coins**
  (their median Calmar: 0.63 on their own coins, under the bar of 0.75; 1.02 on the 25);
- of today's 133 paying books (the candidates), **52 are not** confirmed and profitable on the 25 coins (81 are).

## The measure, fixed before any number is read (`topics/57_review/a2/a17_test.py`)
The portfolio built by the combine card's rules 1 to 5 on the common records (`update.py`'s `select`, unchanged), with
four lists of candidates:
| List | Who is a candidate |
|---|---|
| Today's rule | the 133 paying books (version v6) |
| Today's, and the 26 | those, and the 26 of A2's books confirmed and profitable on the 25 coins |
| **One rule: the common record decides** | every book with a common record that is confirmed and profitable on it (81 of today's and the 26: 107) |
| Today's, less those that fail on the 25 coins | the 81 alone (to tell what the 26 add from what the 52 take away) |
Read: strategies, Sharpe, yearly return, worst fall, the yearly return at a 20 % fall, each year, on the same days.
**A limit said before:** the same 25 coins then choose the candidates and judge the portfolio (the choice is step 6's
own rule, fixed long before, not a search); the final coins, never read, remain the judge of any version.

## Expected outcomes (for "one rule: the common record decides", against today's rule)
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| Q1 | The one rule is better | the yearly return at a 20 % fall higher by at least a tenth (today +47.9 %), none of 2022, 2025, 2026 lower by more than 2 points | propose it for `common/data_use.md` (a candidate: confirmed and profitable on its common record); the operator decides |
| Q2 | Little change | within a tenth | the simpler statement of the rule is the only gain; the operator decides whether it is worth changing |
| Q3 | Worse | lower by more than a tenth, or a falling year lower by more than 2 points | today's rule stands |

## Reading
(2026-11-29, about 17:40 Paris; `topics/57_review/a2/a17_test.json`)

**Outcome: Q3, worse. Today's rule stands.**

| Candidates (on the same 3,864 days) | Candidates | Strategies | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall | 2022 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| **Today's rule** | 133 | 11 | **1.91** | +21.0 % | 9.7 % | **+47.9 %** | +6.7 % | -1.7 % | +0.8 % |
| Today's, and the 26 | 159 | 12 | 1.64 | +18.4 % | 11.1 % | +35.3 % | +2.9 % | -4.9 % | -3.6 % |
| One rule: the common record decides | 107 | 5 | 1.63 | +26.8 % | 18.0 % | +30.4 % | -1.0 % | -5.3 % | +6.3 % |
| Today's, less those failing on the 25 coins | 81 | 4 | 1.85 | +28.7 % | 11.7 % | +54.1 % | -1.3 % | -5.1 % | +6.5 % |

- **Adding the 26 lowers the portfolio** (+35.3 % for +47.9 % at a 20 % fall; all three falling years lower): 2 of
  them enter, and by rules 3 and 4 they push out 4 of today's strategies.
- **Letting the common record decide for everyone lowers it too** (Sharpe 1.63, worst fall 18.0 %): the portfolio
  shrinks to 5 strategies, all trading the rising market's way.
- **Why today's rule does better: the strategies that do not pay alone on the 25 coins are the ones that hold the
  falling years.** Taking them out (last line) raises the yearly return (+28.7 %) and loses 2022 and 2025 (-1.3 and
  -5.1 % for +6.7 and -1.7 %). The falling-market strategies found on the six old coins earn little by themselves on
  25 coins, and they are what makes the portfolio steady.
- So step 6's answer on a strategy's own run, noisy as it is, lets in a mix that the stricter answer on 25 coins
  removes. That is A2's idea seen from the other side, and it works here for these strategies, not for the 143.

**Step back: what one change would a practitioner make?** None to the rule. Two days of measures (B15 to B19, night
11, A2, A17) say the same thing from six sides: the portfolio as built is the best arrangement of what the research
has found, and no change of rule tried improves it. What remains to be known is not in these records: whether it
holds on days and coins nobody has used, which the forward record and the final test answer.
