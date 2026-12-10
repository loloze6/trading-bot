"""The sizing part's proof, the readings not in the result file (../sizing.md): today's deepest fall coin by coin at the
live factors (the base the H006 shares compare with), and the H006 shares read from the result.

    VENV_PYTHON reasoning/replay/validation/sizing/proof.py   (after replay.py H006_spec.json --out H006_result.json)
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[3]
sys.path.insert(0, str(STEPS / "reasoning" / "replay" / "helper"))
import replay as rp  # noqa: E402

FOUR = ["FIL", "DOT", "SHIB", "GRT"]   # the coins H006 names (its statement), read here, not in the part


def four(f1):
    ls, ps = sum(f1["loss_share"][c] for c in FOUR), sum(f1["position_share"][c] for c in FOUR)
    return {"peak": f1["peak"], "trough": f1["trough"], "depth": f1["depth"], "loss_share_4": round(ls, 4),
            "position_share_4": round(ps, 4), "ratio": round(ls / ps, 3),
            "by_coin": {c: {"loss": f1["loss_share"][c], "position": f1["position_share"][c]} for c in FOUR}}


def main():
    sys.path.insert(0, str(rp.JUDGE))
    import judge as jg
    import portfolio_book as pb
    part = rp.part_module("sizing")
    B = pb.Book(jg.ACCOUNT)
    cs = B.file["coin_scaling"]
    today = part.evaluate(B, {"coin_factors": cs["coin_scalar"], "correlation_factor": cs["correlation_factor"]},
                          dict(B.weights), "2024-01-01")
    res = json.loads((HERE / "H006_result.json").read_text())
    rows = {str(r["setting"]): r for r in res["judge"]}
    out = {"today_at_the_live_factors": {"fall_1": four(today["fall_1_at_the_accepted_size"]),
                                         "same_as_the_judge_row_none": all(today[k] == rows["none"][k] for k in rows["none"] if k not in ("setting", "factors_fall_judge"))},
           "replayed": {s: {"window": res["by_setting"][s]["window"], "fall_1": four(rows[s]["fall_1_at_the_accepted_size"]),
                            "calmar_all": rows[s]["calmar_all"], "calmar_judge": rows[s]["calmar_judge"],
                            "factors_fall": rows[s]["factors_fall"], "size": rows[s]["size"],
                            "yearly_accepted_all": rows[s]["yearly_accepted_all"], "yearly_accepted_judge": rows[s]["yearly_accepted_judge"]}
                         for s in res["by_setting"]},
           "none": {k: rows["none"][k] for k in ("calmar_all", "calmar_judge", "factors_fall", "size", "yearly_accepted_all", "yearly_accepted_judge")}}
    (HERE / "proof.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
