# Reasoning campaign proof: report

- Stopped: no open hypothesis remains.
- Turns: 8; step calls: 26; cost: 2.60 USD.
- Portfolio: the live portfolio (default).
- It changes nothing that trades: the changes below go to the operator.

## The hypotheses

| Id | Parent | Aspect | Status | Tests (verdict, challenge) | Statement | Latest reading |
|---|---|---|---|---|---|---|
| H001 | - | market | rejected | H001: comparison, rejected, keep | More falling windows since 2022 explain the flat years. | Within each market kind the return fell after 2022: the market mix does not explain it. |
| H002 | - | execution | rejected | H002: comparison, rejected, keep | The strategies give back the move: the loss is at the exit. | The move kept is the same; the entries lost their edge in falling markets. |
| H003 | - | regime | rejected | H003: comparison, rejected, keep | A regime label holds the portfolio's drawdown. | No regime holds the losses: they spread over all labels. |
| H004 | - | portfolio | supported | H004: change, supported, reopen; H004.2: comparison, supported, keep | One held strategy expired. | 018-05's edge is gone after 2022 on its own trades, against random entries. |
| H005 | - | information | untestable | H005: untestable | The losses come from crowded rises that only funding shows. | - |
| H006 | - | ideas | awaiting the pipeline | H006: pipeline | The ideas are textbook patterns, crowded. | - |
| H007 | H002 | judge | supported | H007: change, supported, keep | A protection that cuts falls is refused for not paying alone. | Keeping the gain helps modestly at every setting of its band. |

## The aspects (the fixed list of `common/hypothesis.md`)

An aspect with no verdict is **not tested**: it is a next thing to test, never a conclusion.

| Aspect | Verdicts | State |
|---|---|---|
| market | 1 | tested (1 rejected) |
| data drawn | 0 | not tested: no hypothesis yet; next: a hypothesis to write (diagnosis or reading) |
| information | 0 | not tested: H005 untestable; next: the operator's decision (information request, pipeline brief or rule change) |
| regime | 1 | tested (1 rejected) |
| ideas | 0 | not tested: H006 awaiting the pipeline; next: the operator's decision (information request, pipeline brief or rule change) |
| test | 0 | not tested: no hypothesis yet; next: a hypothesis to write (diagnosis or reading) |
| judge | 1 | tested (1 supported) |
| portfolio | 2 | tested (2 supported) |
| sizing | 0 | not tested: no hypothesis yet; next: a hypothesis to write (diagnosis or reading) |
| execution | 1 | tested (1 rejected) |

Tested: 5 of 10 (market, regime, judge, portfolio, execution). Not tested: 5 (data drawn, information, ideas, test, sizing).

## The information requests (`common/information.md`)

- H005 (information): {"kind": "funding", "coins": "all", "history": "from 2019", "hypothesis": "H005"}

## The changes the judge found helpful (`common/change.md`), for the operator

- H004 (portfolio): {"kind": "modify", "portfolio": null, "strategies": "all", "modifier": {"name": "stub", "setting": 1}, "candidate": null}; verdict supported, challenge reopen
- H007 (judge): {"kind": "modify", "portfolio": null, "strategies": "all", "modifier": {"name": "stub", "setting": 1}, "candidate": null}; verdict supported, challenge keep

## The pipeline briefs waiting (the operator's switch 3)

- H006 (ideas): Ideas off the textbook patterns, in falling markets, for the portfolio's weak box.

## Rule changes proposed (the operator's: a change to how the workflow decides)

None.

## The cost

| Step | Calls | USD | Seconds |
|---|---|---|---|
| diagnosis | 1 | 0.10 | 0.0 |
| plan_test | 7 | 0.70 | 0.2 |
| comparison | 4 | 0.40 | 0.1 |
| judge | 2 | 0.20 | 0.1 |
| read_test | 6 | 0.60 | 0.2 |
| challenge | 6 | 0.60 | 0.2 |
| all | 26 | 2.60 | 0.9 |
