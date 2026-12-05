"""Topic 62 step 1 (read only): the first bar at which the bot's own AdvancedStrategy is ready on a plan, counted from
the coin's first bar, against required_bars and 2 x required_bars; and whether a forecast at a window's first bar
depends on how much history was fed before it (required_bars vs 2 x required_bars vs the coin's whole history).
Nothing in trading-bot/ is changed: the bot's classes are imported and fed bar by bar, as core/trading_bot.py does
(update, then generate_signals). Why this cannot leak: each bar's forecast is read after feeding bars up to that bar
only; no holdout file is opened (the coins' research CSVs in local_data/ only).
Run: VENV_PYTHON first_ready.py  -> first_ready.json"""
import json, logging, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
BOT = STEPS.parents[1] / "trading-bot"
sys.path.insert(0, str(BOT))
logging.disable(logging.CRITICAL)
from strategies.main_strategy import AdvancedStrategy  # noqa: E402

BT = STEPS / "04_backtest"
PLANS = {  # v8/v13 books: regime-named and not
    "077-01.b1 (choppy agitated)": "replay_night9_fallcalmwide_run/077-01.b1_choppy-agitated-width-graded-rebound_1d",
    "067-02.b1.b1.d3 (choppy calm)": "replay_night9_chopmonth_run/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d",
    "047-01.b1 (falling agitated)": "loop20261203b_r04_run/047-01.b1_scaled-fall-rebound-more-coins_1d",
    "074-01.b1.d2 (no regime)": "night9_fallcalmfade_run/074-01.b1.d2_run-break-fade-steep-slide_1d",
    "031-01.g1.g1.g1.g3 (no regime, 770 d)": "night6_yearlow_run/031-01.g1.g1.g1.g3_volatile-down-day-next-day-rebound_1d",
    "032-01...d2 (no regime, 228 d)": "night7c_chopreversal_run/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d",
}
COINS = sys.argv[1:] or ["kraken_BTCUSD", "kraken_ETHUSD", "kraken_SOLUSD", "kraken_AAVEUSD"]


def bars(coin):
    df = pd.read_csv(BOT / "local_data" / f"{coin}_1d.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df.set_index("timestamp")[["open", "high", "low", "close", "volume"]].astype(float)


def feed(cfg, df):
    """Forecast per bar (None while not ready), as the engine sees it."""
    s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=86400)
    out = []
    for i in range(len(df)):
        s.update(df.iloc[i:i + 1])
        o = s.generate_signals()
        out.append(None if o.regime == "NOT_READY" else (round(float(o.forecast), 12), o.regime))
    return s.required_bars, out


def find(dirpath):
    d = BT / dirpath.split("/")[0] / "backtests"
    hits = [p for p in d.iterdir() if p.name.startswith(dirpath.split("/")[1][:40])]
    return next((p / "config.json" for p in hits if p.name == dirpath.split("/")[1]), hits[0] / "config.json")


res = []
for label, rel in PLANS.items():
    cfg = find(rel)
    for coin in COINS:
        df = bars(coin)
        req, full = feed(cfg, df)
        first = next((i + 1 for i, v in enumerate(full) if v is not None), None)
        row = {"plan": label, "coin": coin, "history_bars": len(df), "required_bars": req,
               "first_ready_bar": first, "two_x": 2 * req}
        # stability: windows starting at bar S fed from S - k (k = req, 2 req) vs from the coin's first bar
        for k_name, k in (("req", req), ("2req", 2 * req)):
            diffs = {"windows": 0, "not_ready_at_start": 0, "bars_compared": 0, "forecast_differs": 0,
                     "regime_differs": 0, "max_abs_forecast_diff": 0.0, "differs_at_first_bar": 0}
            for S in range(2 * req + 50, len(df) - 30, 180):  # window starts every 180 bars, 365-bar windows
                _, part = feed(cfg, df.iloc[S - k:min(len(df), S + 365)])
                part = part[k:]
                ref = full[S:S + len(part)]
                diffs["windows"] += 1
                diffs["not_ready_at_start"] += part[0] is None
                for j, (a, b) in enumerate(zip(part, ref)):
                    diffs["bars_compared"] += 1
                    if a is None or b is None:
                        if a != b:
                            diffs["forecast_differs"] += 1
                            diffs["differs_at_first_bar"] += j == 0
                        continue
                    if abs(a[0] - b[0]) > 1e-9:
                        diffs["forecast_differs"] += 1
                        diffs["differs_at_first_bar"] += j == 0
                        diffs["max_abs_forecast_diff"] = max(diffs["max_abs_forecast_diff"], abs(a[0] - b[0]))
                    diffs["regime_differs"] += a[1] != b[1]
            row["fed_" + k_name] = diffs
        print(json.dumps(row), flush=True)
        res.append(row)
(HERE / "first_ready.json").write_text(json.dumps(res, indent=1))
