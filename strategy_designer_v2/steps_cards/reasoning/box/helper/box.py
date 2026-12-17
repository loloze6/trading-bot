"""box: the reasoning layer's box step (card: ../card.md; designed 2026-12-16, provisional until the operator's
review). Code only, no model call.

  VENV reasoning/box/helper/box.py --campaign C [--portfolio P]

Where should the research search? The box is where the cause sits: the market regime in which the portfolio's side
loses most in the market's costly moves (the why's level 1 quantity, split by each coin-day's regime at the previous
close: the split adds up to the why's total), with each side the how leaves open (both boxes of that regime). Every
regime is listed (nothing filtered) with its loss, its exposure before the costly and the opposite moves and its gap;
"unknown" (no regime that day) is listed, never chosen (no run can aim at it). Checked as the why checks: in the falls
that set the size and on each half. Reads the why's frame (decisions.py) and how/C_run/how.json; writes
box/C_run/box.json, box.md.

Why this cannot leak: a coin-day's regime is the regime contract's daily state at the previous close
(combine/helper/boxes.daily_regimes: closes up to that close); the frame is the explore half, no final coin.
"""
import argparse, json, sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
sys.path.insert(0, str(REASONING / "why" / "helper"))
import decisions as D  # noqa: E402
import chain as C  # noqa: E402
import why as W  # noqa: E402
sys.path.insert(0, str(REASONING.parent / "orchestration" / "combine" / "helper"))

UNKNOWN = "unknown"


def with_regimes(x):
    """Each coin-day's regime at the previous close, the daily calculation of the regime contract."""
    import boxes
    reg = {}
    for c in x.coin.unique():
        days = sorted(x.loc[x.coin == c, "day"].unique())
        prev = [pd.Timestamp(d) - pd.Timedelta(days=1) for d in days]
        reg.update({(c, pd.Timestamp(d)): r for d, r in zip(days, boxes.daily_regimes(c + "USD", prev))})
    return x.assign(box_regime=[reg.get((c, pd.Timestamp(d))) or UNKNOWN for c, d in zip(x.coin, x.day)])


def split(x, costly, opposite, days=None):
    """Per regime: the side's points in the costly and the opposite moves, the exposure per day before each (the
    portfolio's units; the regimes add up to the why's totals) and the gap."""
    if days is not None:
        x = x[x.day.isin(days)]
    g = C.groups(x, "market")
    exp = x.scale * x.pos
    side = 100 * x.scale * x.pos * x.market
    nc, no = x.day[g.isin(costly)].nunique(), x.day[g.isin(opposite)].nunique()
    rows = []
    for r, ix in x.groupby("box_regime").groups.items():
        gi = g.loc[ix]
        ec = float(exp.loc[ix][gi.isin(costly)].sum()) / nc if nc else 0.0
        eo = float(exp.loc[ix][gi.isin(opposite)].sum()) / no if no else 0.0
        rows.append({"regime": r, "side points in the costly moves": round(float(side.loc[ix][gi.isin(costly)].sum()), 1),
                     "side points in the opposite moves": round(float(side.loc[ix][gi.isin(opposite)].sum()), 1),
                     "exposure before the costly moves": round(ec, 4), "exposure before the opposite moves": round(eo, 4),
                     "gap": round(eo - ec, 4)})
    return sorted(rows, key=lambda r: r["side points in the costly moves"])


def choose(rows):
    """The regime where the side loses most in the costly moves ("unknown" never: no run can aim at it)."""
    known = [r for r in rows if r["regime"] != UNKNOWN]
    return known[0]["regime"] if known and known[0]["side points in the costly moves"] < 0 else None


def build(x, how, need):
    ex = need.get("explained by", need)
    costly, opposite = ex["costly"], ex["opposite"]
    x = x.assign(box_regime=x.box_regime.fillna(UNKNOWN)) if "box_regime" in x else with_regimes(x)
    rows = split(x, costly, opposite)
    regime = choose(rows)
    checks = {"the falls that set the size": split(x, costly, opposite, W.falls_days(x))}
    for n, a, b in C.HALVES:
        checks[n] = split(x[(x.day >= a) & (x.day <= b)], costly, opposite)
    rank_in = {n: next((i + 1 for i, r in enumerate([r for r in v if r["regime"] != UNKNOWN]) if r["regime"] == regime), None)
               for n, v in checks.items()}
    sides = ["long", "short"] if "its side" in " ".join(how.get("open", [])) else [need["held side"]]
    return {"regime": regime, "boxes": [f"{regime}, {s}" for s in sides] if regime else [],
            "rule": "the regime where the portfolio's side loses most in the market's costly moves; both sides the how leaves open",
            "by regime": rows, "checks": checks, "rank of the chosen regime in the checks": rank_in,
            "totals": {"side points in the costly moves": round(sum(r["side points in the costly moves"] for r in rows), 1),
                       "gap": round(sum(r["gap"] for r in rows), 4)}}


def markdown(box, portfolio):
    out = [f"# Box, {portfolio} (explore half)", "", f"**The boxes:** {', '.join(box['boxes']) or 'none'} ({box['rule']}).", "",
           "| Regime (previous close) | Side's points in the costly moves | In the opposite moves | Exposure before the costly moves | Before the opposite moves | Gap |",
           "|---|---|---|---|---|---|"]
    out += [f"| {r['regime']} | {r['side points in the costly moves']:+.1f} | {r['side points in the opposite moves']:+.1f} | "
            f"{r['exposure before the costly moves']:.4f} | {r['exposure before the opposite moves']:.4f} | {r['gap']:+.4f} |"
            for r in box["by regime"]]
    t = box["totals"]
    out += [f"| **total** | {t['side points in the costly moves']:+.1f} | | | | {t['gap']:+.4f} |", "",
            "## Checks: the side's points in the costly moves, by regime", "",
            "| Where | " + " | ".join(r["regime"] for r in box["by regime"]) + " | chosen regime's rank |",
            "|---|" + "---|" * (len(box["by regime"]) + 1)]
    for n, v in box["checks"].items():
        d = {r["regime"]: r["side points in the costly moves"] for r in v}
        out.append(f"| {n} | " + " | ".join(f"{d.get(r['regime'], 0):+.1f}" for r in box["by regime"])
                   + f" | {box['rank of the chosen regime in the checks'][n]} |")
    return "\n".join(out) + "\n"


def run(campaign, portfolio, frame=None):
    how = json.loads((REASONING / "how" / f"{campaign}_run" / "how.json").read_text())
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    x = pd.read_pickle(frame) if frame else D.frame(portfolio)[0]
    box = build(x, how, need)
    out = STEP / f"{campaign}_run"
    out.mkdir(parents=True, exist_ok=True)
    (out / "box.json").write_text(json.dumps({"portfolio": str(portfolio), **box}, indent=1) + "\n")
    (out / "box.md").write_text(markdown(box, portfolio))
    return box


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(W.LIVE))
    ap.add_argument("--frame", help="a frame already read (a pickle of decisions.frame, with or without box_regime)")
    a = ap.parse_args(argv)
    box = run(a.campaign, a.portfolio, a.frame)
    print("boxes:", box["boxes"])
    return box


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
