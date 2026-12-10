"""E3 addendum: the judge's numbers on chosen_on alone (2016-2021), today's rule 5, E3 and the variant, read from
e3.json's weights. The same calculation as `judge.evaluate` (the live book, sized to the accepted fall on all years),
its series cut to the days before judge_from. Also combine's step 11 functions on the same days.

    VENV_PYTHON strategy_designer_v2/steps_cards/runs/box_peers_calmar/e3/chosen_period.py
"""
import json, sys
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import e3  # noqa: E402  (the step's helpers on the path)


def main():
    import judge as jg, portfolio_book as pb, combine as cb, update as up
    r = json.loads((HERE / "e3.json").read_text())
    split = pd.Timestamp(r["judge_from"])
    rows = {x["key"]: x for x in json.loads((cb.REG / "books.json").read_text())}
    W = {n: {x["key"]: x[n] for x in r["weights"] if x[n] > 0} for n in ("today", "e3", "variant_min_all")}   # full keys: short names are not unique
    B = pb.Book(jg.ACCOUNT, pb.LIVE)
    for k in sorted(set().union(*W.values()) - set(B.R.columns)):
        jg.join_candidate(B, k)
    out = {"period": [r["chosen_on"][0], str((split - pd.Timedelta("1D")).date())], "judge_frame": {}, "step11": {}}
    for n, w in W.items():
        m0 = B.m
        day = B.daily(w)
        size = pb.ACCEPTED / (2 * B.factors_fall(w))           # as judge.evaluate: sized on all years
        B.m = m0 * (size / B.file["size"])
        try:
            acc = B.daily(w)
        finally:
            B.m = m0
        m = pb.measures(day[day.index < split])
        out["judge_frame"][n] = {"size": round(size, 4), "yearly_accepted": pb.measures(acc[acc.index < split])["yearly"],
                                 "calmar": m["calmar"], "worst_fall": m["worst_fall"], "sharpe": m["sharpe"], "yearly": m["yearly"]}
        d, _ = cb.portfolio(w, rows, up.COMMON)
        d = d[d.index < split]
        out["step11"][n] = {**cb.stats(d), up.AT_FALL: up.at_fall(d)}
        print(n, out["judge_frame"][n], flush=True)
    base = {n: {"size": x["size"], "yearly_accepted_all": x["yearly_accepted_all"]} for n, x in zip(W, r["judge"])}
    # the size here against e3.json's (its weights rounded to 4 decimals in e3.json: a small difference for small weights)
    out["size_minus_e3_json"] = {n: round(out["judge_frame"][n]["size"] - base[n]["size"], 4) for n in W}
    (HERE / "chosen_period.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
