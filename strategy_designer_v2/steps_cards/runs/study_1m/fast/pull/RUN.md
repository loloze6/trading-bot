# Dig 18, pull: a standard remedy for a best-of-many record (asked by the design session, 25 December 05:20 Paris)
**Written before any figure.**
**Where an expected gain enters today's rules: only in who ENTERS, at one bar.** The weights are equal risk and read no return; the choice among those let in is the largest set of different bets and reads none either. Of the bars a strategy must pass at a date, one is put on its expected gain itself: step 6's "own yearly Sharpe above 0" (`06_profitability/helper/rule.yaml`, `sharpe_min`). The pull replaces the raw Sharpe by the pulled one there; the bar stays 0; nothing else changes.
Not used: "above holding" (a comparison on the same days), "above 0 with any window out" (steadiness), the box rule (t above -2: throws out what is shown to lose), step 5's yes (read on the whole record: the judge does not cut it).
**What follows from it:** the pull can only refuse. An hourly strategy is refused when its own record is too short or too noisy to stand against its kind's average. So the kind's average, failures in, decides.
Terms, mark, reading of the reason, and what is expected: head of `pull.py`.
