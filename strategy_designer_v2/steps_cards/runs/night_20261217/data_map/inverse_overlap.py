"""The data map's last lead (record: runs/NIGHT_20261217_DATA_MAP_RUN.md, "The venue's 2020-2021 perpetual history").
How far Kraken Futures' inverse perpetuals (PI_<COIN>USD, 2020-02 on) agree with the linear ones (PF_<COIN>USD, the
live bot's market) on the days both exist: per coin, the daily taker buy share, the liquidation share and the open
interest's daily log change. Writes inverse_overlap.json beside this script.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/night_20261217/data_map/inverse_overlap.py

The rule of the funding stand-in (funding_overlap.py): a stand-in is poor when its correlation with the venue's own
series is below 0.3 or its sign agrees on fewer than 60 % of days.
Why this cannot leak: it measures agreement between two histories; no decision reads it."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / "trading-bot"))
from data.fetchers.kraken_futures_analytics_fetcher import _series

def frame(sym):
    flow = _series(sym, "cvd", "2020-01-01"); liq = _series(sym, "liquidation-volume", "2020-01-01")
    oi = _series(sym, "open-interest", "2020-01-01")
    rows = []
    for t in sorted(flow):
        o = oi.get(t)
        rows.append({"day": pd.Timestamp(t, unit="s"), "buy": float(flow[t]["buy_volume"]), "sell": float(flow[t]["sell_volume"]),
                     "liq": float(liq[t]) if t in liq else np.nan,
                     "oi": float(o[3]) if isinstance(o, list) and len(o) == 4 else np.nan})
    return pd.DataFrame(rows).set_index("day")

out = {}
for coin in ["XBT", "ETH", "LTC", "XRP"]:
    pi, pf = frame(f"PI_{coin}USD"), frame(f"PF_{coin}USD")
    both = pi.join(pf, lsuffix="_pi", rsuffix="_pf", how="inner").iloc[:-1]
    both = both[(both.buy_pf + both.sell_pf > 0) & (both.buy_pi + both.sell_pi > 0)]
    bs_pi = both.buy_pi / (both.buy_pi + both.sell_pi) - 0.5; bs_pf = both.buy_pf / (both.buy_pf + both.sell_pf) - 0.5
    ls_pi = both.liq_pi / (both.buy_pi + both.sell_pi); ls_pf = both.liq_pf / (both.buy_pf + both.sell_pf)
    oc_pi = np.log(both.oi_pi.where(both.oi_pi > 0)).diff(); oc_pf = np.log(both.oi_pf.where(both.oi_pf > 0)).diff()
    ok = lambda a, b: pd.concat([a, b], axis=1).replace([np.inf, -np.inf], np.nan).dropna()
    r = {"pi_first_day": str(pi.index.min().date()), "pf_first_day": str(pf.index.min().date()), "overlap_days": int(len(both))}
    for name, a, b in [("buy_share", bs_pi, bs_pf), ("liquidation_share", ls_pi, ls_pf), ("open_interest_change", oc_pi, oc_pf)]:
        x = ok(a, b)
        r[name] = {"days": int(len(x)), "correlation": round(float(x.iloc[:, 0].corr(x.iloc[:, 1])), 3) if len(x) > 2 else None,
                   "same_sign": round(float((np.sign(x.iloc[:, 0]) == np.sign(x.iloc[:, 1])).mean()), 3) if len(x) else None}
    by_year = {}
    for y in sorted(set(both.index.year)):
        x = ok(bs_pi[bs_pi.index.year == y], bs_pf[bs_pf.index.year == y])
        z = ok(ls_pi[ls_pi.index.year == y], ls_pf[ls_pf.index.year == y])
        pi_usd = float((both.buy_pi + both.sell_pi)[both.index.year == y].median())
        by_year[int(y)] = {"days": int(len(x)), "buy_share_correlation": round(float(x.iloc[:, 0].corr(x.iloc[:, 1])), 3),
                           "buy_share_same_sign": round(float((np.sign(x.iloc[:, 0]) == np.sign(x.iloc[:, 1])).mean()), 3),
                           "liquidation_share_correlation": round(float(z.iloc[:, 0].corr(z.iloc[:, 1])), 3),
                           "inverse_median_daily_volume_usd_millions": round(pi_usd / 1e6, 1)}
    r["by_year"] = by_year
    r["pi_volume_unit_vs_pf"] = round(float((both.buy_pi + both.sell_pi).median() / (both.buy_pf + both.sell_pf).median()), 1)
    out[coin] = r
    print(coin, json.dumps(r))
(HERE / "inverse_overlap.json").write_text(json.dumps(out, indent=1))
