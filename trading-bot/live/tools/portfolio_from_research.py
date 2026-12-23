"""Write a portfolio folder from a research portfolio version (live_preparation/02_portfolio_config.md).

    python live/tools/portfolio_from_research.py VERSION --coins "BTC, ETH, ..." --out portfolios/<name>
        [--accepted-fall 0.40] [--max-leverage 3] [--no-coin-scaling] [--tested-size]

Reads the research version (strategy_designer_v2/steps_cards/orchestration/combine/portfolios/<VERSION>/portfolio.json:
its strategies and weights), finds each strategy's plan as the research finds it (common_record.find_plan) and copies
its config unchanged into <out>/strategies/; its bar size is the plan's `data-bar`. The coins are given (stage 3's
choice). Writes <out>/portfolio.json. The folder is what trades; the bot never reads the research's folders while running.

The sizing factors (strategy_designer_v2/steps_cards/common/sizing.md; live_preparation/03_coin_scaling.md, 03_size.md):
by default the tool asks the research's helper (orchestration/combine/helper/sizing.py, `for_version`) for the version's
factors on the coins given and the accepted fall, and writes them: the block `coin_scaling` (on; each coin's factor, the
default for a coin with no research record, the correlation factor, the reference daily volatility, the measure), the
`size` (the max drawdown factor) and `sizing_source` (the version, the helper's commit, the accepted fall, the worst
fall at the factors). With them, the two limits of topic 70 (strategy_designer_v2/steps_cards/common/leverage.md;
live_preparation/03_safety_stop.md, 03_bot_parameters.md): `stop_fall`, the safety stop, which is the accepted fall itself
(one decision: the fall the operator accepts is the fall at which the bot stops), and `max_leverage`, the cap (3, the
operator's, 2026-12-07). `--no-coin-scaling`: none of them, the file as before (no block, size 1 by its absence, no
stop, no cap).
`--tested-size` (2026-12-23): the factors are not measured again but copied from the version's test 3 (its record
path_to_live.json; strategy_designer_v2/steps_cards/common/path_to_live.md): measured on the live coins' own backtests, at the
costs the live bot really pays, so what trades is what was compared. Refused unless test 3 answered BETTER on the same coins and
the same accepted fall. The file for a go-live is written with it; test 3 itself, which measures them, without.
The price series: run with the setting PRICE_SERIES=joined (data/price_series.py), it also writes `price_series`, so the
bot decides on the series the version was tested on (live/candles.py); then `live/tools/warm_up_history.py` writes the
history it warms up on. Without the setting: no field, Kraken Futures' own candles, the file as before.
Why this cannot leak: the factors are volatilities and a worst fall of past research records, fixed numbers in the file.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

BOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOT))
MAX_LEVERAGE = 3  # the cap: positions at most 3 x the account (topic 70; the operator, 2026-12-07)
STEPS = BOT.parent / "strategy_designer_v2" / "steps_cards"


def sizing_fields(version, coins, accepted_fall, max_leverage=MAX_LEVERAGE):
    """The fields the sizing factors write in portfolio.json (common/sizing.md), from the research's helper, with the
    two limits (common/leverage.md): the safety stop at the accepted fall, the cap at max_leverage."""
    sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
    import sizing
    f = sizing.for_version(version, coins, accepted_fall)
    return {"sizing_source": {"version": f["version"], "commit": f["commit"], "accepted_fall": f["accepted_fall"],
                              "worst_fall_at_the_factors": f["worst_fall_at_the_factors"]},
            "size": f["max_drawdown_factor"], "stop_fall": f["accepted_fall"], "max_leverage": max_leverage,
            "coin_scaling": {"on": True, "measured_on": f["measured_on"], "daily_target": f["reference_daily_vol"],
                             "correlation_factor": f["correlation_factor"], "coin_scalar": f["coin_factor"],
                             "default_scalar": f["default_coin_factor"]}}


def tested_fields(version, coins, accepted_fall, max_leverage=MAX_LEVERAGE):
    """The same fields, copied from the version's test 3 (the size it was compared at)."""
    f = STEPS / "orchestration" / "combine" / "portfolios" / version / "path_to_live.json"
    test = (json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}).get("3") or {}
    if test.get("answer") != "BETTER":
        sys.exit(f"{version}: no tested size: test 3 says {test.get('answer') or 'nothing yet'}")
    size = test["shown"]["new"]["size"]
    if set(size["coin_factor"]) != set(coins) or size["accepted_fall"] != accepted_fall:
        sys.exit(f"{version}: test 3 was made on other coins or another accepted fall ({size['accepted_fall']}): asked again first")
    return {"sizing_source": {"version": version, "commit": test["commit"], "accepted_fall": accepted_fall,
                              "worst_fall_at_the_factors": size["worst_fall_at_the_factors"], "measured_by": "test 3", "costs": size["costs"]},
            "size": size["max_drawdown_factor"], "stop_fall": accepted_fall, "max_leverage": max_leverage,
            "coin_scaling": {"on": True, "measured_on": size["measured_on"], "daily_target": size["reference_daily_vol"],
                             "correlation_factor": size["correlation_factor"], "coin_scalar": {c: size["coin_factor"][c] for c in coins},
                             "default_scalar": size["default_coin_factor"]}}


def build(version, coins, out, accepted_fall=None, coin_scaling=True, max_leverage=MAX_LEVERAGE, tested_size=False):
    """`accepted_fall`: None = the research's default (sizing.ACCEPTED_FALL); it is also the safety stop.
    `coin_scaling` False: no sizing fields, no stop, no cap (the file as before)."""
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
        sized = (tested_fields if tested_size else sizing_fields)(version, coins, accepted_fall, max_leverage)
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
    from data import price_series
    series = {"price_series": price_series.JOINED} if price_series.name() == price_series.JOINED else {}
    doc = {"research_version": version, "research_commit": version_doc.get("commit"), **sized, **series,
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
    a.add_argument("--max-leverage", type=float, default=MAX_LEVERAGE,
                   help="the cap: positions at most this many times the account (default 3, topic 70)")
    a.add_argument("--no-coin-scaling", action="store_true",
                   help="write no sizing factors: no coin_scaling block, no size (1), no sizing_source, no stop, no cap")
    a.add_argument("--tested-size", action="store_true", help="copy the size and the factors from the version's test 3 (for a go-live)")
    args = a.parse_args()
    if args.tested_size and args.no_coin_scaling:
        a.error("--tested-size and --no-coin-scaling exclude each other")
    cap = int(args.max_leverage) if float(args.max_leverage).is_integer() else args.max_leverage
    print(build(args.version, [c.strip().upper() for c in args.coins.split(",") if c.strip()], args.out,
                args.accepted_fall, not args.no_coin_scaling, cap, args.tested_size))
