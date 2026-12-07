"""F10 (leverage), measured hour by hour on v8's common records (research windows), at the live factors:
- leverage = the open positions' total value (long and short alike) / the account's total;
- the move against every position at once that Kraken's liquidation needs: 1 / leverage - the maintenance rate
  (cross margin: the whole account backs every position);
- the portfolio's worst hour and worst day (its own loss, at the factors), what a safety stop checked every hour lets
  through.
Two coin lists: the 25 research coins (factors of v8's sizing.json) and the 20 live coins (factors of
trading-bot/portfolios/v8_20coins_sized on master; 14 of them have research records, the 6 others are absent).
A coin's position: its strategies' positions x weights, summed (opposite bets cancel), x its coin factor, x the
correlation factor, x the max drawdown factor (`size`). The account gives each coin 1 / (number of coins).
Leverage at an hour = the coins' mean of |coin's position| over the coins with a record that hour (so a coin with no
record counts as an average one; the backtest's own sum / number of coins is kept as `as_backtested`).
A bar's position is held from its close for one bar length. Kraken's margin rates: public instruments API (first
tier; the second starts at 250,000 USD or more per position). Writes leverage_measured.json here.

Why this cannot leak: it reads only positions the strategies held and prices at or before each hour; it decides nothing.

  VENV_PYTHON leverage_measured.py
"""
import json, subprocess, sys, urllib.request
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
ROOT = STEPS.parents[1]
v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
sz25 = json.loads((STEPS / "orchestration/combine/portfolios/v8/sizing.json").read_text())
sz20 = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show",
                                           "f38cc6dd9bb8f6737de43a200267f070b646bd74:trading-bot/portfolios/v8_20coins_sized/portfolio.json"]))
BAR_H = {"1h": 1, "4h": 4, "1d": 24}
HOURS = pd.date_range("2016-01-01", "2026-09-02", freq="h")

# --- the strategies' weighted positions, per coin and hour ---
net, cover, close = {}, {}, {}
for b in v8["books"]:
    run, i = b["key"].split("__", 1)
    bh = BAR_H[i.rsplit("_", 1)[-1]]
    d = pd.read_csv(STEPS / "04_backtest" / run / "common/backtests" / i / "chart_bars.csv.gz",
                    usecols=["coin", "timestamp", "close", "position"])
    d["t"] = pd.to_datetime(d.timestamp, format="ISO8601") + pd.to_timedelta(bh, unit="h")     # the bar's close
    for c, g in d.groupby("coin"):
        s = g.set_index("t").position.reindex(HOURS, method="ffill", limit=bh - 1) if bh > 1 else g.set_index("t").position.reindex(HOURS)
        net.setdefault(c, np.zeros(len(HOURS)))
        cover.setdefault(c, np.zeros(len(HOURS), bool))
        net[c] += np.nan_to_num(s.to_numpy()) * b["weight"]
        cover[c] |= s.notna().to_numpy()
        if bh == 1 and c not in close:
            close[c] = g.set_index("t").close.reindex(HOURS)
coins_all = sorted(net)
NET = pd.DataFrame(net, index=HOURS)[coins_all]
COV = pd.DataFrame(cover, index=HOURS)[coins_all]
PX = pd.DataFrame(close, index=HOURS).reindex(columns=coins_all)
RET = PX.pct_change(fill_method=None).shift(-1)          # the move over the next hour, earned by the position held now

# --- Kraken's margin rates (first tier) ---
inst = {i["symbol"].upper(): i for i in json.loads(urllib.request.urlopen(urllib.request.Request(
    "https://futures.kraken.com/derivatives/api/v3/instruments", headers={"User-Agent": "research-client"}), timeout=30).read())["instruments"]}


def rates(c):
    sym = "PF_" + ("XBT" if c == "BTCUSD" else c[:-3]) + "USD"
    m = inst.get(sym, {}).get("marginLevels") or [{}]
    return {"initial": m[0].get("initialMargin"), "maintenance": m[0].get("maintenanceMargin"),
            "second_tier_from_usd_units": m[1].get("numNonContractUnits") if len(m) > 1 else None}


def q(s):
    return {"mean": round(float(s.mean()), 3), "p99": round(float(s.quantile(.99)), 3), "max": round(float(s.max()), 3),
            "max_at": str(s.idxmax())[:13]}


def measure(name, coins, cf, corr, mdd, n_list):
    have = [c for c in coins if c in coins_all]
    f = pd.Series({c: cf[c] for c in have}) * corr * mdd
    pos = NET[have] * f                                          # a coin's position, in units of its money
    cov = COV[have]
    n_present = cov.sum(axis=1)
    hours = n_present >= 1
    lev_c = pos.abs().where(cov)
    lev = lev_c.mean(axis=1)[hours]                              # the account's leverage (absent coins as average ones)
    as_bt = (lev_c.sum(axis=1) / n_list)[hours]
    m = pd.Series({c: rates(c)["maintenance"] or np.nan for c in have})
    maint = (lev_c * m).sum(axis=1).div(n_present)[hours]        # the maintenance margin, share of the account
    adverse = (1 - maint) / lev.where(lev > 0)                   # the move against every position at once that liquidates
    port_h = (pos * RET[have]).where(cov).mean(axis=1)[hours]    # the account's return over the next hour
    port_h = port_h[RET[have].notna().any(axis=1)[hours]]
    eq = (1 + port_h.fillna(0)).cumprod()
    port_d = eq.resample("D").last().pct_change(fill_method=None).dropna()
    daily_max = lev.resample("D").max().dropna()
    yearly = {str(y): q(g) for y, g in lev.groupby(lev.index.year)}
    per_coin = {c: {"leverage_of_its_money": q(pos[c].abs()[cov[c]]), **rates(c),
                    "initial_margin_max_share_of_its_money": round(float(pos[c].abs()[cov[c]].max() * (rates(c)["initial"] or np.nan)), 4)}
                for c in have}
    return {"coins_in_list": n_list, "coins_with_records": len(have), "absent": [c for c in coins if c not in coins_all],
            "factors": {"correlation": corr, "max_drawdown_factor": mdd},
            "hours": int(hours.sum()), "coins_present_median": float(n_present[hours].median()),
            "leverage_hourly": q(lev), "leverage_as_backtested_hourly": q(as_bt),
            "leverage_daily_peak": q(daily_max), "leverage_by_year": yearly,
            "share_of_hours_above": {str(k): round(float((lev > k).mean()), 4) for k in (1, 2, 3, 4)},
            "maintenance_margin_share_of_account": q(maint),
            "move_against_all_positions_to_liquidation_at_peak": round(float(adverse.min()), 3),
            "worst_hour": {"loss": round(float(port_h.min()), 4), "at": str(port_h.idxmin())[:13]},
            "worst_day": {"loss": round(float(port_d.min()), 4), "at": str(port_d.idxmin())[:10]},
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4),
            "per_coin": per_coin}


out = {"what": "v8, common records, hour by hour, at the live factors",
       "research_25": measure("research_25", list(sz25["coin_factor"]), sz25["coin_factor"], sz25["correlation_factor"],
                              sz25["max_drawdown_factor"], 25),
       "live_20": measure("live_20", sz20["coins"], sz20["coin_scaling"]["coin_scalar"], sz20["coin_scaling"]["correlation_factor"],
                          sz20["size"], 20)}
(HERE / "leverage_measured.json").write_text(json.dumps(out, indent=1) + "\n")
for k in ("research_25", "live_20"):
    o = out[k]
    print(k, {x: o[x] for x in ("coins_with_records", "hours", "coins_present_median", "leverage_hourly", "leverage_as_backtested_hourly",
                               "leverage_daily_peak", "share_of_hours_above", "maintenance_margin_share_of_account",
                               "move_against_all_positions_to_liquidation_at_peak", "worst_hour", "worst_day", "worst_fall")})
