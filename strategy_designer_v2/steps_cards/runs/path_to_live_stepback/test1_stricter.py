"""Step back, test 1: would a stricter check have chosen strategies that go on earning? For the 290 candidates: the t of the daily return read up to a
date, against the t after it. From steps_cards: VENV_PYTHON runs/path_to_live_stepback/test1_stricter.py"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
C = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(C / p) for p in ("orchestration/portfolio_rule_judge/helper", "orchestration/combine/helper", "common", "runs/path_to_live_stepback")]
import judge_rule as J  # noqa: E402
from test1_candidates import t  # noqa: E402


def one(k):
    d = J.common(k); d = d[d.ret.notna()]; day = d.groupby("day").ret.mean()
    return {"old": t(day["2016":"2021"]), "recent": t(day["2022":"2023"]), "all_to_2023": t(day[:"2023"]), "after": t(day["2024":]),
            "sharpe_after": float(day["2024":].mean() / day["2024":].std() * 365 ** .5) if day["2024":].std() > 0 else np.nan}


if __name__ == "__main__":
    K = json.loads((C / "orchestration/combine/portfolios/v27/portfolio.json").read_text())["candidates"]
    with ProcessPoolExecutor(2) as ex:
        r = pd.DataFrame(list(ex.map(one, K, chunksize=8))).dropna()
    print(len(r), "rank correlation with t after 2024:", r.corr("spearman")["after"].round(2).to_dict())
    print("all: median Sharpe from 2024 %.2f, gaining %.0f%%" % (r.sharpe_after.median(), 100 * (r.sharpe_after > 0).mean()))
    for lab, m in (("t to 2023 >= 2", r.all_to_2023 >= 2), ("t to 2023 >= 3", r.all_to_2023 >= 3), ("t 2022-23 >= 0", r.recent >= 0), ("t 2022-23 >= 1", r.recent >= 1),
                   ("t 2022-23 < 0", r.recent < 0), ("old >= 2 and recent >= 1", (r.old >= 2) & (r.recent >= 1))):
        g = r[m]; print(f"{lab}: {len(g)} strategies, median Sharpe from 2024 {g.sharpe_after.median():.2f}, gaining {100 * (g.sharpe_after > 0).mean():.0f}%")
