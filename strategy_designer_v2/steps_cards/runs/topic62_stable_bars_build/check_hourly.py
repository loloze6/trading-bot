"""Topic 62 build (2026-12-04): does the stable-bars rule hold on the 1h and 4h books (step 1 measured daily ones
only)? For each plan and coin, windows of 500 bars every 1,500 bars: the forecasts fed `k` bars before the window
(k = required_bars, 2 x required_bars, stable_bars) against the same strategy fed 3 x stable_bars more history
(a reference far longer than any k). Read only: the bot's own AdvancedStrategy (this tree's code) fed bar by bar, as
core/trading_bot.py does (update, then generate_signals).
Why this cannot leak: each bar's forecast is read after feeding bars up to that bar only; the coins' research CSVs
in trading-bot/local_data/ only, no holdout file is opened.
Run: VENV_PYTHON check_hourly.py -> check_hourly.json"""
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
PLANS = {  # (run, backtest folder, bar seconds): the 1h and 4h books whose stable bars exceed their required bars
    "N2-04.e1 (1h, regime)": ("hold_paying_run", "N2-04_slow-and-fast-momentum.e1_short-horizon-dual-momentum-continuation_1h", 3600),
    "001-02 (1h, no regime)": ("hourly_run", "001-02_rsi-low-extreme-reversal-up_1h", 3600),
    "091-01.c1 (4h, regime)": ("night11_riserun_run", "091-01.c1_long-up-runs-keep-rising_4h", 14400),
}
COINS = ["kraken_BTCUSD", "kraken_ETHUSD"]


def bars(coin, bar):
    df = pd.read_csv(BOT / "local_data" / f"{coin}_{bar}.csv")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df.set_index("timestamp")[["open", "high", "low", "close", "volume"]].astype(float)


def feed(cfg, df, sec):
    s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=sec)
    out = []
    for i in range(len(df)):
        s.update(df.iloc[i:i + 1])
        o = s.generate_signals()
        out.append(None if o.regime == "NOT_READY" else round(float(o.forecast), 12))
    return out


res = []
for label, (run, folder, sec) in PLANS.items():
    cfg = BT / run / "backtests" / folder / "config.json"
    if not cfg.exists():
        cfg = next((BT / run / "backtests").glob(folder[:60] + "*")) / "config.json"
    s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=sec)
    req, stable = s.required_bars, s.stable_bars
    bar = folder.rsplit("_", 1)[-1]
    for coin in COINS:
        df = bars(coin, bar)
        ks = {"required_bars": req, "two_x": 2 * req, "stable_bars": stable}
        d = {k: {"windows": 0, "bars": 0, "differs": 0, "not_ready_at_start": 0} for k in ks}
        ref_extra = 3 * stable
        for S in range(ref_extra + 2 * req + 10, len(df) - 500, 1500):
            ref = feed(cfg, df.iloc[S - ref_extra - 2 * req:S + 500], sec)[ref_extra + 2 * req:]
            for name, k in ks.items():
                part = feed(cfg, df.iloc[S - k:S + 500], sec)[k:]
                d[name]["windows"] += 1
                d[name]["not_ready_at_start"] += part[0] is None
                for a, b in zip(part, ref):
                    d[name]["bars"] += 1
                    d[name]["differs"] += (a is None) != (b is None) or (a is not None and abs(a - b) > 1e-9)
        row = {"plan": label, "coin": coin, "required_bars": req, "stable_bars": stable, "two_x": 2 * req, **d}
        print(json.dumps(row), flush=True)
        res.append(row)
(HERE / "check_hourly.json").write_text(json.dumps(res, indent=1))
