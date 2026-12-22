"""Step back on common/path_to_live.md, test 1: on what coins and years the candidates' proof rests (v27's 290 candidates, their
common records). Reads only (its cache: the portfolio rule judge's). From steps_cards: VENV_PYTHON runs/path_to_live_stepback/test1_candidates.py OUT.csv"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
C = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(C / p) for p in ("orchestration/portfolio_rule_judge/helper", "orchestration/combine/helper", "common")]
import judge_rule as J  # noqa: E402


def t(x):
    x = x.dropna(); return float(x.mean() / x.std() * len(x) ** 0.5) if len(x) > 30 and x.std() > 0 else np.nan


def one(k):
    d = J.common(k); d = d[d.ret.notna()]
    day = d.groupby("day").ret.mean(); held = d[d.prev_position.fillna(0) != 0]
    pnl = d.groupby("coin").ret.sum(); n = held.groupby("coin").size().sort_values(ascending=False)
    top = n.index[:2]
    return {"key": k, "t_all": t(day), "t_16_21": t(day[:"2021"]), "t_22": t(day["2022":]), "t_25": t(day["2025":]),
            "t_without_top2_coins": t(d[~d.coin.isin(top)].groupby("day").ret.mean()), "coins": d.coin.nunique(),
            "coins_gaining": float((pnl > 0).mean()), "top2_share_of_bets": float(n[:2].sum() / max(n.sum(), 1)),
            "bets_before_2022": float((held.day < "2022").mean()), "gain_before_2022": float(day[:"2021"].sum() / day.sum()) if day.sum() else np.nan,
            "cases": len(held)}


if __name__ == "__main__":
    P = json.loads((C / "orchestration/combine/portfolios/v27/portfolio.json").read_text())
    with ProcessPoolExecutor(4) as ex:
        r = pd.DataFrame(list(ex.map(one, P["candidates"], chunksize=8)))
    r["held"] = r.key.isin([b["key"] for b in P["books"]])
    r.to_csv(sys.argv[1], index=False)
    for lab, g in (("290 candidates", r), ("v27's 37", r[r.held])):
        print(lab, "| median:", g.drop(columns=["key", "held"]).median().round(2).to_dict())
        print("  share with: return t from 2022 >= 2 %.0f%%, between 0 and 2 %.0f%%, < 0 %.0f%% | t_25 < 0 %.0f%% | t < 2 without its two main coins %.0f%% | < 12 coins %.0f%% | gains on < 60%% of coins %.0f%%" % tuple(
            100 * x for x in ((g.t_22 >= 2).mean(), ((g.t_22 >= 0) & (g.t_22 < 2)).mean(), (g.t_22 < 0).mean(), (g.t_25 < 0).mean(), (g.t_without_top2_coins < 2).mean(), (g.coins < 12).mean(), (g.coins_gaining < .6).mean())))
