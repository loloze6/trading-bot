"""Write a portfolio folder from a research portfolio version (live_preparation/02_portfolio_config.md).

    python live/tools/portfolio_from_research.py VERSION --coins "BTC, ETH, ..." --out portfolios/<name>
        [--accepted-fall 0.40] [--no-coin-scaling]

Reads the research version (strategy_designer_v2/steps_cards/orchestration/combine/portfolios/<VERSION>/portfolio.json:
its strategies and weights), finds each strategy's plan as the research finds it (common_record.find_plan) and copies
its config unchanged into <out>/strategies/; its bar size is the plan's `data-bar`. The coins are given (stage 3's
choice). Writes <out>/portfolio.json. The folder is what trades; the bot never reads the research's folders while running.

The sizing factors (strategy_designer_v2/steps_cards/common/sizing.md; live_preparation/03_coin_scaling.md, 03_size.md):
by default the tool asks the research's helper (orchestration/combine/helper/sizing.py, `for_version`) for the version's
factors on the coins given and the accepted fall, and writes them: the block `coin_scaling` (on; each coin's factor, the
default for a coin with no research record, the correlation factor, the reference daily volatility, the measure), the
`size` (the max drawdown factor) and `sizing_source` (the version, the helper's commit, the accepted fall, the worst
fall at the factors). `--no-coin-scaling`: none of them, the file as before (no block, size 1 by its absence).
Why this cannot leak: the factors are volatilities and a worst fall of past research records, fixed numbers in the file.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

BOT = Path(__file__).resolve().parents[2]
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"


def sizing_fields(version, coins, accepted_fall):
    """The fields the sizing factors write in portfolio.json (common/sizing.md), from the research's helper."""
    sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
    import sizing
    f = sizing.for_version(version, coins, accepted_fall)
    return {"sizing_source": {"version": f["version"], "commit": f["commit"], "accepted_fall": f["accepted_fall"],
                              "worst_fall_at_the_factors": f["worst_fall_at_the_factors"]},
            "size": f["max_drawdown_factor"],
            "coin_scaling": {"on": True, "measured_on": f["measured_on"], "daily_target": f["reference_daily_vol"],
                             "correlation_factor": f["correlation_factor"], "coin_scalar": f["coin_factor"],
                             "default_scalar": f["default_coin_factor"]}}


def build(version, coins, out, accepted_fall=None, coin_scaling=True):
    """`accepted_fall`: None = the research's default (sizing.ACCEPTED_FALL). `coin_scaling` False: no sizing fields."""
    sys.path[:0] = [str(STEPS / "orchestration" / "common_record" / "helper"), str(STEPS / "common"),
                    str(STEPS / "04_backtest" / "helper")]
    import common_record as cr
    books = {b["key"]: b for b in json.loads((STEPS / "orchestration" / "ideas_similarities_check" / "register"
                                              / "books.json").read_text(encoding="utf-8"))}
    version_doc = json.loads((STEPS / "orchestration" / "combine" / "portfolios" / version / "portfolio.json")
                             .read_text(encoding="utf-8"))
    out = Path(out)
    if out.exists():
        sys.exit(f"{out} exists: give a new folder")
    coins = [c if c.endswith("USD") else f"{c}USD" for c in coins]
    sized = {}
    if coin_scaling:
        if accepted_fall is None:
            sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
            import sizing
            accepted_fall = sizing.ACCEPTED_FALL
        sized = sizing_fields(version, coins, accepted_fall)
    (out / "strategies").mkdir(parents=True)
    strategies = []
    for b in version_doc["books"]:
        r = books[b["key"]]
        plan, _, _ = cr.find_plan(r["run"], r["id"])
        cfg = plan.with_name(r["id"] + "_config.json")
        bar = re.search(r"(?m)^data-bar:\s*(\S+)", plan.read_text(encoding="utf-8")).group(1)
        dest = out / "strategies" / f"{r['id']}.json"
        shutil.copyfile(cfg, dest)
        strategies.append({"config": f"strategies/{dest.name}", "bar": bar, "weight": b["weight"],
                           "research": {"key": b["key"], "plan": str(plan.relative_to(STEPS))}})
    doc = {"research_version": version, "research_commit": version_doc.get("commit"), **sized,
           "coins": coins, "strategies": strategies}
    (out / "portfolio.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("version")
    a.add_argument("--coins", required=True, help='e.g. "BTC, ETH" (research naming, USD added)')
    a.add_argument("--out", required=True)
    a.add_argument("--accepted-fall", type=float, default=None,
                   help="the worst fall accepted (default: the research's, sizing.ACCEPTED_FALL, 0.40)")
    a.add_argument("--no-coin-scaling", action="store_true",
                   help="write no sizing factors: no coin_scaling block, no size (1), no sizing_source")
    args = a.parse_args()
    print(build(args.version, [c.strip().upper() for c in args.coins.split(",") if c.strip()], args.out,
                args.accepted_fall, not args.no_coin_scaling))
