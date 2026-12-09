"""MOVE_KEPT (runs/MOVE_KEPT_RUN.md): the share of each trade's move v21's 17 strategies keep, by kind of market.

  VENV_PYTHON runs/move_kept/move_kept.py      writes runs/move_kept/trades.csv.gz (kept out of git), groups.csv,
                                                per_strategy.csv, summary.json

Reads finished common records (their trade diagnostics and chart bars) and the local price files; no backtest, no model
call. Why this cannot leak: it reads finished records after the fact; no strategy's decision reads it. The regime of a
trade is the one at the last day's close at or before its entry bar.
"""
import json, sys
from pathlib import Path
import gzip

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import pinned  # noqa: E402
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as ap  # noqa: E402
from lib import coin_days  # noqa: E402
import regime as R  # noqa: E402
import boxes as bx  # noqa: E402

V = "v21"
FROM_2022 = pd.Timestamp("2022-01-01")
ENGINE_CLEAN_SINCE = pd.Timestamp("2026-11-23", tz="UTC")   # records made from then: engine MFE without the entry bar
MIN_TRADES = 20


def prices(coin, bar, cache={}):
    if (coin, bar) not in cache:
        p = pd.read_csv(bx.DATA / f"kraken_{coin}_{bar}.csv", usecols=["timestamp", "high", "low", "close"])
        p["timestamp"] = pd.to_datetime(p.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
        cache[(coin, bar)] = p.drop_duplicates("timestamp").sort_values("timestamp").reset_index(drop=True)
    return cache[(coin, bar)]


def regimes_at_close(rec):
    """Per coin: each day's last bar timestamp and the regime at it (the record's columns, boxes.day_regimes)."""
    b = coin_days(rec)
    b["regime"] = bx.day_regimes(b, rec, bx.DATA).to_numpy()
    b["ts"] = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
    b = b.sort_values("ts").drop_duplicates(["coin", "ts"])
    return {c: g[["ts", "regime"]].reset_index(drop=True) for c, g in b.groupby("coin")}


def made_utc(coin_dir):
    for m in sorted(coin_dir.glob("w*/manifest.json")):
        return pd.Timestamp(json.loads(m.read_text())["created_utc"])
    return None


def excursions(t, px):
    """MFE without the entry bar, its peak bar, the MAE, and the best close reached (what an exit decided at a bar's
    close could have kept) with its bar, per trade, from the price file (clean_excursions.py)."""
    idx = pd.Series(np.arange(len(px)), index=px.timestamp)
    ei = idx.reindex(t.entry_time).to_numpy()
    xi = idx.reindex(t.exit_time).to_numpy()
    hi, lo, cl = px.high.to_numpy(float), px.low.to_numpy(float), px.close.to_numpy(float)
    mfe, mae, peak, best_close, peak_close, held = (np.full(len(t), np.nan) for _ in range(6))
    for j, (e, x, p, d) in enumerate(zip(ei, xi, t.entry_price.to_numpy(float), t.direction.to_numpy())):
        if np.isnan(e) or np.isnan(x) or x <= e:
            continue
        e, x = int(e), int(x)
        h, l = hi[e + 1: x + 1], lo[e + 1: x + 1]
        fav = h / p - 1 if d == "long" else 1 - l / p
        adv = 1 - l / p if d == "long" else h / p - 1
        k = int(np.argmax(fav))
        mfe[j], mae[j], peak[j] = max(100 * fav[k], 0.0), max(100 * adv.max(), 0.0), k + 1
        c = cl[e + 1: x + 1] / p - 1 if d == "long" else 1 - cl[e + 1: x + 1] / p
        kc = int(np.argmax(c))
        best_close[j], peak_close[j], held[j] = 100 * c[kc], kc + 1, x - e
    return mfe, mae, peak, best_close, peak_close, held


def placebo(t, px, bounds, rng, draws=5):
    """The same coin, side and bars held, entered at a random bar of the same test window (`draws` times; their mean):
    what the coin gives with no idea at all. From the entry bar's close, no fees, no slippage."""
    ts = px.timestamp.to_numpy()
    hi, lo, cl = px.high.to_numpy(float), px.low.to_numpy(float), px.close.to_numpy(float)
    out = np.full((len(t), 3), np.nan)
    for j, (et, n, d) in enumerate(zip(t.entry_time.to_numpy(), t.bars_held.to_numpy(), t.direction.to_numpy())):
        if np.isnan(n):
            continue
        n = int(n)
        w = np.searchsorted(bounds[0], et, side="right") - 1
        if w < 0:
            continue
        a, b = np.searchsorted(ts, bounds[0][w]), np.searchsorted(ts, bounds[1][w]) - 1 - n
        if b <= a:
            continue
        acc = []
        for e in rng.integers(a, b + 1, draws):
            p = cl[e]
            if d == "long":
                fav, c = hi[e + 1: e + n + 1] / p - 1, cl[e + 1: e + n + 1] / p - 1
            else:
                fav, c = 1 - lo[e + 1: e + n + 1] / p, 1 - cl[e + 1: e + n + 1] / p
            acc.append((max(100 * fav.max(), 0.0), 100 * c[-1], 100 * c.max()))
        out[j] = np.mean(acc, axis=0)
    return out


def window_bounds():
    w = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
    return (pd.to_datetime([x["test"]["start"] for x in w]).to_numpy(),
            (pd.to_datetime([x["test"]["end"] for x in w]) + pd.Timedelta(days=1)).to_numpy())


def trades_of(key, r, rng):
    rec = ap.record_of(r)
    bar = R.record_bar(rec)
    regs = regimes_at_close(rec)
    cat = ap.category_of(r)
    src = cat.get("source_of_return", [])
    src = " + ".join(src) if isinstance(src, list) else str(src or "")
    parts = []
    for f in sorted(rec.glob("*/windows/trade_diagnostics.json.gz")):
        coin = f.parent.parent.name
        t = pd.DataFrame(json.loads(gzip.open(f).read())["trades"])
        if t.empty:
            continue
        t["entry_time"] = pd.to_datetime(t.entry_time).dt.tz_localize(None)
        t["exit_time"] = pd.to_datetime(t.exit_time).dt.tz_localize(None)
        t = t.drop_duplicates(["direction", "entry_time"]).sort_values("entry_time").reset_index(drop=True)
        t["mfe_clean"], t["mae_clean"], t["peak_bar"], t["best_close"], t["peak_close_bar"], t["bars_held"] = excursions(t, prices(coin, bar))
        t[["pl_mfe", "pl_realised", "pl_best_close"]] = placebo(t, prices(coin, bar), window_bounds(), rng)
        g = regs.get(coin)
        if g is not None:
            m = pd.merge_asof(t[["entry_time"]].reset_index(), g, left_on="entry_time", right_on="ts",
                              direction="backward").set_index("index")
            t["regime"] = m.regime.reindex(t.index)
        else:
            t["regime"] = None
        made = made_utc(f.parent.parent)
        t["engine_clean"] = bool(made is not None and made >= ENGINE_CLEAN_SINCE)
        t["coin"] = coin
        parts.append(t)
    t = pd.concat(parts, ignore_index=True)
    t["key"], t["id"], t["bar"], t["source"] = key, r["id"], bar, src
    return t


def window_kind(t, periods):
    w = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
    starts = pd.to_datetime([x["test"]["start"] for x in w])
    ends = pd.to_datetime([x["test"]["end"] for x in w]) + pd.Timedelta(days=1)
    n = np.searchsorted(starts.to_numpy(), t.entry_time.to_numpy(), side="right")   # 1-based window number
    ok = (n >= 1) & (t.entry_time.to_numpy() < ends.to_numpy()[np.clip(n - 1, 0, len(w) - 1)])
    t["w"] = np.where(ok, n, 0)
    hr = periods.set_index("window").holding_return
    t["window_market"] = t.w.map(lambda x: "up" if hr.get(x, 0) > 0 else ("down" if hr.get(x, 0) < 0 else None))
    return t


def stats(x):
    pos = x[x.mfe_clean > 0]
    big = x[x.mfe_clean >= 1]
    return {"trades": len(x), "mfe_zero": int((x.mfe_clean == 0).sum()),
            "median_mfe": x.mfe_clean.median(), "median_realised": x.realized_return.median(),
            "mean_realised": x.realized_return.mean(),
            "median_share_kept": pos.share_kept.median(),
            "sum_realised_over_sum_mfe": x.realized_return.sum() / x.mfe_clean.sum() if x.mfe_clean.sum() > 0 else np.nan,
            "median_left": x.left.median(), "mean_left": x.left.mean(),
            "share_mfe_ge_1pct": (x.mfe_clean >= 1).mean(),
            "median_peak_bar": pos.peak_bar.median(), "median_peak_place": pos.peak_place.median(),
            "median_bars_held": x.bars_held.median(), "median_peak_close_bar": pos.peak_close_bar.median(),
            "median_given_back_mfe_ge_1": big.given_back.median(), "trades_mfe_ge_1": len(big),
            "share_peak_in_first_half": (pos.peak_place <= 0.5).mean(),
            "median_best_close": x.best_close.median(),
            "median_share_of_best_close_kept": x[x.best_close > 0].eval("realized_return / best_close").median(),
            "median_close_left": (x.best_close - x.realized_return).median(),
            # the placebo is the mean of 5 draws per trade: compared by means and sums only (a median of means is not
            # a median of draws)
            "mean_mfe": x.mfe_clean.mean(), "placebo_mean_mfe": x.pl_mfe.mean(),
            "mean_best_close": x.best_close.mean(), "placebo_mean_best_close": x.pl_best_close.mean(),
            "placebo_mean_realised": x.pl_realised.mean(),
            "placebo_sum_realised_over_sum_mfe": x.pl_realised.sum() / x.pl_mfe.sum() if x.pl_mfe.sum() > 0 else np.nan,
            "excess_mean_realised": (x.realized_return - x.pl_realised).mean(),
            "excess_mean_mfe": (x.mfe_clean - x.pl_mfe).mean(),
            "excess_mean_best_close": (x.best_close - x.pl_best_close).mean()}


def main():
    pinned.ensure()
    p, rows, weights = ap.version(V)
    rng = np.random.default_rng(0)
    periods = pd.read_csv(STEPS / "orchestration" / "portfolio_analysis" / V / "periods.csv")
    t = pd.concat([trades_of(k, rows[k], rng) for k in weights], ignore_index=True)
    t = window_kind(t, periods)
    t["period"] = np.where(t.entry_time < FROM_2022, "before 2022", "from 2022")
    t["trend"] = t.regime.str.split(" ").str[0]
    t["share_kept"] = np.where(t.mfe_clean > 0, t.realized_return / t.mfe_clean, np.nan)
    t["left"] = t.mfe_clean - t.realized_return
    t["given_back"] = np.where(t.mfe_clean >= 1, t.left / t.mfe_clean, np.nan)
    t["peak_place"] = t.peak_close_bar / t.bars_held
    t["short_id"] = t.id.str.split("_").str[0].str[:6] + " " + t.id.str.split("_").str[-2]
    check = t[t.engine_clean & t.mfe_clean.notna()]
    t.drop(columns=[c for c in ("trade_id",) if c in t]).to_csv(HERE / "trades.csv.gz", index=False, float_format="%.5g")

    # groups (pooled; reading, not the test)
    rows_out = []
    def add(name, sel, **lab):
        rows_out.append({"grouping": name, **lab, **stats(sel)})
    for side, s in t.groupby("direction"):
        add("side", s, side=side)
        for per, x in s.groupby("period"):
            add("side x period", x, side=side, period=per)
        for col in ("trend", "regime", "window_market"):
            for v, x in s.groupby(col):
                add(col, x, side=side, value=v)
                for per, y in x.groupby("period"):
                    add(col + " x period", y, side=side, value=v, period=per)
        for src in ("trend", "reversal", "seasonality"):
            x = s[s.source.str.split(" + ", regex=False).apply(lambda z: src in z)]
            for v, y in x.groupby("trend"):
                add("source x trend", y, side=side, source=src, value=v)
            for v, y in x.groupby("window_market"):
                add("source x window_market", y, side=side, source=src, value=v)
        for v, x in s.groupby("exit_reason"):
            add("exit_reason", x, side=side, value=v)
    long3 = t[t.bars_held >= 3]                      # the peak's place says something only on trades of 3+ bars
    for (bar, side), x in long3.groupby(["bar", "direction"]):
        add("held 3+ bars: bar x side", x, side=side, value=bar)
        for v, y in x.groupby("trend"):
            add("held 3+ bars: bar x side x trend", y, side=side, value=bar + " " + v)
        for v, y in x.groupby("window_market"):
            add("held 3+ bars: bar x side x window_market", y, side=side, value=bar + " " + v)
            for per, z in y.groupby("period"):
                add("held 3+ bars: bar x side x window_market x period", z, side=side, value=bar + " " + v, period=per)
    for (bar, side), x in t.groupby(["bar", "direction"]):
        add("bar x side", x, side=side, value=bar)
    g = pd.DataFrame(rows_out)
    g.to_csv(HERE / "groups.csv", index=False, float_format="%.4g")

    # per strategy and side (the test)
    per = []
    for (k, side), s in t.groupby(["key", "direction"]):
        row = {"strategy": s.short_id.iloc[0], "bar": s.bar.iloc[0], "source": s.source.iloc[0], "side": side,
               "trades": len(s)}
        for per_name, x in s.groupby("period"):
            for wm, y in x.groupby("window_market"):
                tag = f"{wm}_{'before' if per_name == 'before 2022' else 'from'}2022"
                row[f"n_{tag}"] = len(y)
                row[f"mean_realised_{tag}"] = y.realized_return.mean()
                row[f"placebo_mean_realised_{tag}"] = y.pl_realised.mean()
                row[f"mean_best_close_{tag}"] = y.best_close.mean()
                row[f"placebo_mean_best_close_{tag}"] = y.pl_best_close.mean()
        for label, col, a, b in (("trend", "trend", "falling", "rising"), ("window", "window_market", "down", "up")):
            for scope, x in (("all", s), ("from2022", s[s.period == "from 2022"]), ("before2022", s[s.period == "before 2022"])):
                for v in (a, b):
                    y = x[(x[col] == v) & (x.mfe_clean > 0)]
                    row[f"{label}_{scope}_{v}_n"] = len(y)
                    row[f"{label}_{scope}_{v}_kept"] = y.share_kept.median()
                    row[f"{label}_{scope}_{v}_mfe"] = y.mfe_clean.median()
                    row[f"{label}_{scope}_{v}_realised"] = x[x[col] == v].realized_return.mean()
        per.append(row)
    per = pd.DataFrame(per)
    per.to_csv(HERE / "per_strategy.csv", index=False, float_format="%.4g")

    summary = {"version": V, "trades": len(t), "strategies": int(t.key.nunique()),
               "trades_no_price_match": int(t.mfe_clean.isna().sum()),
               "regime_unknown": int(t.regime.isna().sum()),
               "engine_clean_records_trades": len(check),
               "engine_clean_mfe_within_0.01pt": float((check.mfe - check.mfe_clean).abs().le(0.01).mean()) if len(check) else None,
               "tests": {}}
    for label, a, b in (("trend", "falling", "rising"), ("window", "down", "up")):
        for scope in ("all", "from2022", "before2022"):
            for side in ("long", "short", "both"):
                x = per if side == "both" else per[per.side == side]
                ok = x[(x[f"{label}_{scope}_{a}_n"] >= MIN_TRADES) & (x[f"{label}_{scope}_{b}_n"] >= MIN_TRADES)]
                d = 100 * (ok[f"{label}_{scope}_{a}_kept"] - ok[f"{label}_{scope}_{b}_kept"])
                ratio = ok[f"{label}_{scope}_{a}_mfe"] / ok[f"{label}_{scope}_{b}_mfe"]
                summary["tests"][f"{label}_{scope}_{side}"] = {
                    "compared": f"{a} vs {b}", "strategy_sides": len(ok), "lower_in_" + a: int((d < 0).sum()),
                    "median_diff_points": float(d.median()) if len(ok) else None,
                    "median_mfe_ratio": float(ratio.median()) if len(ok) else None,
                    "median_kept_" + a: float(ok[f"{label}_{scope}_{a}_kept"].median()) if len(ok) else None,
                    "median_kept_" + b: float(ok[f"{label}_{scope}_{b}_kept"].median()) if len(ok) else None}
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
