"""F9: a strategy's record with its forecast rescaled, without the engine (a 4h rerun takes hours here).
On 074-01 and 092-01 every bar that speaks is a separate event (a run-breaking bar: two never follow each other), so
the position each event opens is its forecast / 10 x the coin's volatility factor (capped at 2). With a new forecast
on that event, the position is scaled by new / old (capped at 2) until the next event; the book's return on each bar
by the same ratio. Approximations, named: overlapping holds take the latest event's ratio; costs scale with the
position. Validated against the engine's own rerun of 074-01 at target 10 (rerun.py, measure.py's "074_target10").

  used by measure.py: emulate(record, new_forecast) -> a chart_bars-like frame (coin, window, timestamp, position, value)
"""
import numpy as np, pandas as pd


def emulate(record, new):
    """new: {coin: Series of the new forecast indexed by timestamp (str or datetime)}."""
    d = pd.read_csv(f"{record}/chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "forecast", "position", "value"])
    out = []
    for (coin, w), g in d.groupby(["coin", "window"], sort=False):
        g = g.sort_values("timestamp").copy()
        nf = new[coin]
        nf = nf[~nf.index.duplicated()]
        ts = pd.to_datetime(g.timestamp, format="ISO8601", utc=True)
        idx = pd.to_datetime(nf.index, format="ISO8601", utc=True) if not isinstance(nf.index, pd.DatetimeIndex) else nf.index
        f_new = pd.Series(nf.to_numpy(float), index=idx).reindex(ts).fillna(0).to_numpy()
        f_old = g.forecast.fillna(0).to_numpy(float)
        ratio = np.where(np.abs(f_old) > 1e-9, f_new / np.where(np.abs(f_old) > 1e-9, f_old, 1), np.nan)
        ratio = pd.Series(ratio).ffill().fillna(1.0).to_numpy()
        pos_old = g.position.to_numpy(float)
        pos_new = np.clip(pos_old * ratio, -2, 2)
        r_old = g.value.pct_change().fillna(0).to_numpy()
        prev_old, prev_new = np.r_[0, pos_old[:-1]], np.r_[0, pos_new[:-1]]
        scale = np.where(np.abs(prev_old) > 1e-9, prev_new / np.where(np.abs(prev_old) > 1e-9, prev_old, 1),
                         np.where(np.abs(pos_old) > 1e-9, pos_new / np.where(np.abs(pos_old) > 1e-9, pos_old, 1), 1.0))
        val = g.value.iloc[0] * np.cumprod(1 + r_old * scale)
        out.append(pd.DataFrame({"coin": coin, "window": w, "timestamp": g.timestamp.to_numpy(),
                                 "forecast": np.round(f_new, 2), "position": pos_new, "value": val}))
    return pd.concat(out, ignore_index=True)
