"""Short ideas, a picture (runs/SHORT_IDEAS_PICTURE_RUN.md), question 2: a night record's daily positions rebuilt from
its committed trades, written as a chart file in a scratch record that regime_or_strategy.py --record reads unchanged.

  VENV_PYTHON topics/57_review/short_ideas/rebuild.py RECORD OUT_RECORD

RECORD: a backtest record (its coins' windows/trade_diagnostics.json.gz, w*/manifest.json and w*/metrics.json: a window is
the last `bar_equity.n_bars_total` bars up to the manifest's end), its run.md, config.json.
OUT_RECORD: a scratch folder (never in the repository): run.md and config.json copied, chart_bars.csv.gz written
(coin, window, timestamp, position, value), check.json (the rebuilt return beside the engine's, per coin and window).

The rebuild: a trade enters at its entry bar's close and leaves at its exit bar's close (its prices are those closes);
its size is its share of the book, |net_portfolio_return_pct / realized_return| (the cost folded in: an approximation;
under a 0.5 % move the coin's median size, capped at 2);
the position at a bar's close is the signed sum of the trades open after it. The value moves by the position held at
the previous close times the coin's close-to-close return; no cost. Why this cannot leak: it is read after the fact,
by a person, from finished records; nothing a step reads is written.
"""
import gzip, json, shutil, sys
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parents[5] / "trading-bot" / "local_data"
MIN_MOVE = 0.5      # a trade whose price moved under 0.5 % gives no reliable size: the coin's median size
MAX_SIZE = 2.0      # a position is at most twice the book (forecast 20 / 10)
FINAL = {"XLMUSD", "SOLUSD", "DASHUSD", "UNIUSD", "LINKUSD", "FETUSD", "SHIBUSD"}


def bar_of(run_md):
    for line in run_md.splitlines():
        if line.startswith("- Data:"):
            return line.split(";")[1].strip().split()[0]
    raise ValueError("no bar size in run.md")


def prices(coin, bar):
    p = pd.read_csv(DATA / f"kraken_{coin}_{bar}.csv", usecols=["timestamp", "close"])
    p["timestamp"] = pd.to_datetime(p.timestamp)
    return p.set_index("timestamp").close


def rebuild(rec, out):
    rec, out = Path(rec), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for f in ("run.md", "config.json"):
        shutil.copy(rec / f, out / f)
    bar = bar_of((rec / "run.md").read_text())
    parts, check = [], []
    for cdir in sorted(p for p in rec.iterdir() if p.is_dir()):
        coin = cdir.name
        if coin in FINAL or not (cdir / "windows" / "trade_diagnostics.json.gz").exists():
            continue
        trades = json.loads(gzip.open(cdir / "windows" / "trade_diagnostics.json.gz").read())["trades"]
        px = prices(coin, bar)
        for w in sorted(cdir.glob("w*/manifest.json")):
            m = json.loads(w.read_text())["data"]
            met_all = json.loads((w.parent / "metrics.json").read_text())
            n = int(met_all.get("bar_equity", {}).get("n_bars_total") or 0)   # the recorded bars: the data's last n
            end = pd.Timestamp(m["end"]).tz_localize(None)
            c = px[px.index <= end].iloc[-n:] if n else px.iloc[:0]
            start = c.index[0] if len(c) else end
            if len(c) < 2:
                continue
            pos = pd.Series(0.0, index=c.index)
            sizes = [abs(t["net_portfolio_return_pct"] / t["realized_return"]) for t in trades
                     if abs(t["realized_return"] or 0) >= MIN_MOVE]
            usual = float(np.median(sizes)) if sizes else 0.0
            for t in trades:
                e, x = pd.Timestamp(t["entry_time"]), pd.Timestamp(t["exit_time"])
                if not (start <= e <= end):
                    continue
                rr = t["realized_return"] or 0.0
                size = min(abs(t["net_portfolio_return_pct"] / rr), MAX_SIZE) if abs(rr) >= MIN_MOVE else usual
                sign = 1.0 if t["direction"] == "long" else -1.0
                pos[(pos.index >= e) & (pos.index < x)] += sign * size
            r = c.pct_change().fillna(0.0)
            value = (1 + pos.shift(1).fillna(0.0) * r).cumprod()
            parts.append(pd.DataFrame({"coin": coin, "window": w.parent.name,
                                       "timestamp": c.index.strftime("%Y-%m-%dT%H:%M:%S"),
                                       "position": pos.to_numpy(), "value": value.to_numpy()}))
            met = met_all["core"]
            check.append({"coin": coin, "window": w.parent.name, "rebuilt_pct": round(100 * (value.iloc[-1] - 1), 3),
                          "engine_pct": met.get("net_return_pct")})
    if parts:
        pd.concat(parts, ignore_index=True).to_csv(out / "chart_bars.csv.gz", index=False)
    (out / "check.json").write_text(json.dumps(check) + "\n")
    return check


if __name__ == "__main__":
    ch = rebuild(sys.argv[1], sys.argv[2])
    d = pd.DataFrame(ch)
    if len(d):
        print(len(d), "coin-windows; rebuilt minus engine (points): median",
              round(float((d.rebuilt_pct - d.engine_pct).median()), 3), "corr",
              round(float(np.corrcoef(d.rebuilt_pct, d.engine_pct)[0, 1]), 3))
