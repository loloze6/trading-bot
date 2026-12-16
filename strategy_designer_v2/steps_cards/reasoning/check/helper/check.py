"""check: did a find make the portfolio stronger, and for the reason the chain gave? (designed 2026-12-16 night,
provisional: `runs/REASONING_E2E_NIGHT_RUN.md`, "The check"). Code only, no model call.

  VENV reasoning/check/helper/check.py --candidate REGISTER_KEY --campaign C [--portfolio P] [--judge RESULT.json]

1. Stronger: the judge's `add` (`reasoning/judge`), read from its result file (--judge) or run here.
2. For the reason given: the why chain rerun with the find added (its common record joined to the book, the weights
   given again by rule 5, as the judge does) and the need read from it: the gap and its t against the portfolio's.
   Needs the find's full record under `why/records/` (`runs/why_records/why_records.py`), like the held ones.
Writes check/C_run/<short>.json and .md.

Why this cannot leak: the explore half and no final coin for 2 (the why's frame); 1 is the judge's frame.
"""
import argparse, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
for p in ("why", "need", "judge"):
    sys.path.insert(0, str(REASONING / p / "helper"))
import decisions as D  # noqa: E402
import why as W  # noqa: E402
import need as N  # noqa: E402


def gap_with(portfolio, candidate):
    """The why chain and the need on the portfolio with the candidate added (rule 5 weights)."""
    import portfolio_book as pb
    import judge as J
    import update as up
    B = pb.Book(538.0, portfolio)
    keys = list(B.weights)
    J.join_candidate(B, candidate)
    w = J.rule5(up.cells(B.rows, keys + [candidate]), keys + [candidate])
    x, info = D.frame(portfolio, book=B, weights=w)
    chain = W.build(x, {pb.short(k): {**D.config_elements(B.rows[k]), "id": B.rows[k]["id"]} for k in x.strategy.unique()})
    return N.build(chain), {pb.short(k): round(v, 4) for k, v in w.items()}


def judged(result):
    r = json.loads(Path(result).read_text())
    none = next(x for x in r["rows"] if x["setting"] == "none")
    add = next(x for x in r["rows"] if x["setting"] != "none")
    return {"helps": r.get("verdict", {}).get("helps", add.get("helps")) if isinstance(r.get("verdict"), dict) else add.get("helps"),
            "yearly at the accepted fall, all years": [none["yearly_accepted_all"], add["yearly_accepted_all"]],
            "yearly at the accepted fall, judge part": [none["yearly_accepted_judge"], add["yearly_accepted_judge"]],
            "gain, all years (points a year)": round(100 * (add["yearly_accepted_all"] - none["yearly_accepted_all"]), 2),
            "gain, judge part (points a year)": round(100 * (add["yearly_accepted_judge"] - none["yearly_accepted_judge"]), 2)}


def run(candidate, campaign, portfolio, judge_result=None):
    import portfolio_book as pb
    base = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    need, w = gap_with(portfolio, candidate)
    out = {"candidate": candidate, "portfolio": str(portfolio),
           "stronger (the judge)": judged(judge_result) if judge_result else None,
           "for the reason given (the need's gap)": {
               "without": {"gap": base["split"]["total"]["gap"], "t": base["split"]["total"]["t"],
                           "in the falls that set the size": base["checks"]["in the falls that set the size"]["total"]["gap"]},
               "with": {"gap": need["split"]["total"]["gap"], "t": need["split"]["total"]["t"],
                        "in the falls that set the size": need["checks"]["in the falls that set the size"]["total"]["gap"]},
               "wider": need["split"]["total"]["gap"] > base["split"]["total"]["gap"]},
           "weights with it": w}
    d = STEP / f"{campaign}_run"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{pb.short(candidate)}.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(W.LIVE))
    ap.add_argument("--judge")
    a = ap.parse_args(argv)
    print(json.dumps(run(a.candidate, a.campaign, a.portfolio, a.judge), indent=1))


if __name__ == "__main__":
    main()
