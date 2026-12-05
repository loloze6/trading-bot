"""Fix of RSIPullbackComponent (2026-12-04): is each forecast the same whatever extra history is loaded?
For each book that uses the class and each coin (BTC, ETH), 4 windows of 500 bars spread over the coin's file: the
forecasts fed stable_bars before the window against the same strategy fed 3 x stable_bars more (2 load sizes). The
strategy is the bot's own AdvancedStrategy of the code tree given (--tree), fed bar by bar as core/trading_bot.py does.
Why this cannot leak: each bar's forecast is read after feeding bars up to that bar only; the coins' research CSVs in
trading-bot/local_data/ only, no holdout file is opened.
Run: VENV_PYTHON check_load.py --tree TREE OUT.json"""
import argparse, json, logging, sys
from pathlib import Path
import pandas as pd

a = argparse.ArgumentParser()
a.add_argument("--tree", type=Path, required=True)
a.add_argument("out", type=Path)
args = a.parse_args()
BOT = args.tree.resolve() / "trading-bot"
STEPS = args.tree.resolve() / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(BOT))
logging.disable(logging.CRITICAL)
from strategies.main_strategy import AdvancedStrategy  # noqa: E402

T = STEPS / "03_test_plan"
BOOKS = {  # the register and portfolio books that use the class (their plans' configs), and 001-02, the finding's book
    "001-01.a1.c1 trend 1d": T / "validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-trend-continuation_1d_config.json",
    "001-01.a1.c1 uptrend 1d": T / "validation_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1d_config.json",
    "010-03.e1 1d": T / "hold_paying_run/plans/010-03_rsi-above-streak-continuation.e1_rsi-side-predicts-next-week_1d_config.json",
    "001-01.a1.c1 uptrend 1h": T / "retest_1h_run/plans/001-01_rsi-high-extreme-reversal.a1_rsi-high-reversal-wider-sample.c1_high-rsi-uptrend-continuation_1h_config.json",
    "010-03.e1 1h": T / "retest_1h_run/plans/010-03_rsi-above-streak-continuation.e1_rsi-side-predicts-next-week_1h_config.json",
    "001-02 1h": T / "hourly_run/plans/001-02_rsi-low-extreme-reversal-up_1h_config.json",
}
SEC = {"1d": 86400, "1h": 3600}


def bars(coin, bar):
    df = pd.read_csv(BOT / "local_data" / f"kraken_{coin}_{bar}.csv")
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
for label, cfg in BOOKS.items():
    bar = label.rsplit(" ", 1)[-1]
    sec = SEC[bar]
    s = AdvancedStrategy(config_path=str(cfg), candle_interval_seconds=sec)
    k = s.stable_bars
    for coin in ("BTCUSD", "ETHUSD"):
        df = bars(coin, bar)
        extra = 3 * k
        first, last = extra + k, len(df) - 500
        starts = [first + i * (last - first) // 3 for i in range(4)] if last > first else []
        d = {"windows": 0, "bars": 0, "differs": 0, "not_ready": 0}
        for S in starts:
            ref = feed(cfg, df.iloc[S - k - extra:S + 500], sec)[k + extra:]
            part = feed(cfg, df.iloc[S - k:S + 500], sec)[k:]
            d["windows"] += 1
            for x, y in zip(part, ref):
                d["bars"] += 1
                d["not_ready"] += x is None
                d["differs"] += (x is None) != (y is None) or (x is not None and abs(x - y) > 1e-9)
        row = {"book": label, "coin": coin, "required_bars": s.required_bars, "stable_bars": k, **d}
        print(json.dumps(row), flush=True)
        res.append(row)
args.out.write_text(json.dumps(res, indent=1))
