"""B17 (runs/B17_RUN.md): inside a family of strategies, do the coins of the higher half of a criterion earn more than
those of the lower half, among the coins present on the same day? Reads the candidates' common records (the bot's
backtests on the 25 coins); no model call, no engine. Writes by_coin.csv and by_category.csv.

WHY THIS CANNOT LEAK: every criterion of a coin-day is computed from closes and volumes up to that day's close
(G apart: today's snapshot, shown apart); the return compared is earned from that close to the next."""
import csv, json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
import coins  # noqa: E402
import boxes  # noqa: E402
from lib import coin_profile  # noqa: E402

CHECK_FROM = pd.Timestamp(coins.CHECK_FROM)
YEAR = 365


def coin_table():
    """One row per coin-day: the criteria, each from data up to that day's close."""
    px, vol = {}, {}
    for c in coins.portfolio_group():
        d = pd.read_csv(coins.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close", "volume"])
        d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
        d = d.drop_duplicates("day").set_index("day")
        px[c], vol[c] = d.close.astype(float), (d.close * d.volume).astype(float)
    btc_ret, btc_trend = px["BTC"].pct_change(), coin_profile(px["BTC"]).trend
    snap = pd.read_csv(STEPS / "common" / "universe_measure_2026-11-28.csv").set_index("coin")
    cat = {x: k for k, v in coins.CATEGORIES.items() for x in v}
    rows = []
    for c in px:
        ret = px[c].pct_change()
        t = pd.DataFrame({"trend": coin_profile(px[c]).trend})
        t["A_with_market"] = np.where(t.trend.isna() | btc_trend.reindex(t.index).isna() | (c == "BTC"), np.nan,
                                      (t.trend == btc_trend.reindex(t.index)).astype(float))
        t["B_tied_to_btc"] = np.nan if c == "BTC" else ret.rolling(YEAR, min_periods=180).corr(btc_ret.reindex(ret.index))
        t["C_traded_value"] = vol[c].rolling(YEAR, min_periods=180).median()
        t["D_swing"] = ret.rolling(YEAR, min_periods=180).std()
        t["E_age_years"] = (t.index - px[c].index[0]).days / 365.25
        t["G_perp_to_spot"] = snap.perp_median_daily_usd_3m.get(c, np.nan) / snap.value_median_3m.get(c, np.nan)
        t["category"], t["coin"] = cat[c], f"{c}USD"
        rows.append(t.reset_index().rename(columns={"index": "day"}))
    return pd.concat(rows, ignore_index=True)


def family(side, trend):
    if trend == "rising" and side == "long":
        return "rising markets, long"
    if trend == "falling" and side == "long":
        return "falling markets, long"
    if trend in ("falling", "choppy") and side == "short":
        return "falling or choppy markets, short"
    return "other"


def strategy_days(table):
    """Every candidate's coin-days in a position, with its family and the coin-day's criteria."""
    parts, fam = [], {}
    for f in sorted((STEPS / "orchestration" / "common_record").glob("*_run/*.json")):
        r = json.loads(f.read_text())
        b = boxes.coin_days(STEPS / r["record"])
        if b is None or b.empty:
            continue
        b["ret"] = b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1
        b = b[(b.position.abs() > 1e-9) & b.ret.notna()].merge(table, on=["coin", "day"], how="left")
        b = b[b.trend.notna()]
        if b.empty:
            continue
        side = "long" if (b.position > 0).mean() >= 0.9 else "short" if (b.position < 0).mean() >= 0.9 else "both"
        key = f"{r['run']}/{r['id']}"
        fam[key] = family(side, b.trend.value_counts().idxmax())
        parts.append(b.assign(strategy=key, family=fam[key]).drop(columns=["window", "value", "position", "timestamp"], errors="ignore"))
    return pd.concat(parts, ignore_index=True), fam


def weekly_t(diff):
    """diff: a daily series of (higher half - lower half). Weekly sums, their mean (bps a week) and t."""
    w = diff.dropna().resample("7D").sum()
    w = w[w != 0]
    if len(w) < 20:
        return len(w), float("nan"), float("nan")
    return len(w), 1e4 * w.mean(), w.mean() / w.std(ddof=1) * np.sqrt(len(w))


def compare(d, crit):
    """Each day: the family's mean return on the coins above the day's median of the criterion, minus below it (A:
    with the market minus alone). Coins are split among those the family holds that day."""
    x = d[d[crit].notna()]
    if crit == "A_with_market":
        hi = x[crit] == 1
    else:
        med = x.groupby("day")[crit].transform("median")
        x, hi = x[x[crit] != med], None
        hi = x[crit] > x.groupby("day")[crit].transform("median")
    a, b = x[hi].groupby("day").ret.mean(), x[~hi].groupby("day").ret.mean()
    both = pd.concat([a, b], axis=1, keys=["hi", "lo"]).dropna()
    return both.hi - both.lo, 1e4 * both.hi.mean(), 1e4 * both.lo.mean()


def main():
    table = coin_table()
    d, fam = strategy_days(table)
    counts = pd.Series(fam).value_counts()
    (HERE / "families.json").write_text(json.dumps(dict(sorted(fam.items())), indent=1) + "\n")
    print("strategies by family:", counts.to_dict(), "| coin-days in a position:", len(d))
    out = []
    for name in [n for n in counts.index if n != "other"]:
        g = d[d.family == name]
        print(f"\n== {name}: {counts[name]} strategies, {len(g)} coin-days in a position")
        print(f"{'criterion':16} {'higher bps/day':>14} {'lower bps/day':>13} | {'before 2022: weeks':>18} {'bps/wk':>7} {'t':>6} | {'2022 on: weeks':>14} {'bps/wk':>7} {'t':>6} | {'all: t':>7}")
        for crit in ("A_with_market", "B_tied_to_btc", "C_traded_value", "D_swing", "E_age_years", "G_perp_to_spot"):
            diff, hi, lo = compare(g, crit)
            n1, m1, t1 = weekly_t(diff[diff.index < CHECK_FROM])
            n2, m2, t2 = weekly_t(diff[diff.index >= CHECK_FROM])
            n, m, t = weekly_t(diff)
            out.append({"family": name, "criterion": crit, "higher_bps_day": round(hi, 2), "lower_bps_day": round(lo, 2),
                        "weeks_before_2022": n1, "bps_week_before_2022": round(m1, 1), "t_before_2022": round(t1, 2),
                        "weeks_2022_on": n2, "bps_week_2022_on": round(m2, 1), "t_2022_on": round(t2, 2),
                        "weeks": n, "bps_week": round(m, 1), "t": round(t, 2)})
            print(f"{crit:16} {hi:14.1f} {lo:13.1f} | {n1:18d} {m1:7.1f} {t1:6.2f} | {n2:14d} {m2:7.1f} {t2:6.2f} | {t:7.2f}")
    with open(HERE / "by_coin.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    c = d[d.family != "other"].groupby(["family", "category"]).agg(coin_days=("ret", "size"), bps_day=("ret", lambda s: 1e4 * s.mean())).round(1)
    c2 = d[(d.family != "other") & (d.day >= CHECK_FROM)].groupby(["family", "category"]).agg(coin_days_2022_on=("ret", "size"), bps_day_2022_on=("ret", lambda s: 1e4 * s.mean())).round(1)
    c = c.join(c2)
    c.to_csv(HERE / "by_category.csv")
    print("\n== F, by category (mean return a day in a position, bps)\n" + c.to_string())


if __name__ == "__main__":
    main()
