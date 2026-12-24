"""The gain the machine's shapes expect over the next 6 hours, each hour and coin (a signal for direction 2, whatever it is worth alone).
  import shape_gain;  E = shape_gain.expected("binance")   or "kraken"; hour (the bar's start) x coin, a fraction (0.01 = 1 %), + up; NaN before 1,000 past shapes (Binance: from 2018; Kraken: from 2016)
What it is: the last 24 closes, scaled by the coin's own swing, are compared with every past shape of the source's coins (one every 6 hours); E = the average of what followed the 200 nearest,
minus that of all past shapes, times the coin's present swing over 6 hours. Made by ../shapes2.py; the first call takes about 3 minutes, then it is read from the home folder (outside git).
What it is worth alone (to 2021): real before costs on both sources (timing t 6.5 on Binance, 6.8 one hour late), 22 to 42 bps a trade against 19 paid: no variant passes on Binance.
Why this can't leak: at the hour stamped t it uses closes to t + 1h; a month's past shapes are those whose 6 following hours were closed before the month. ../shapes2.py test cuts the later bars:
nothing before changes. Stops at 2021-12-31."""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
def expected(source="binance"):
    f = Path.home() / f"shapes_E_{source}.pkl"
    if not f.exists(): import checks, shapes2; shapes2.expected(checks.get(source, "1h"))[0].astype("f4").to_pickle(f)
    return pd.read_pickle(f)
if __name__ == "__main__":
    for s in ("binance", "kraken"): e = expected(s); assert e.index[-1] <= pd.Timestamp("2021-12-31 23:00"); print(s, e.shape, int(e.notna().sum().sum()), "sayings, from", e.dropna(how="all").index[0], "| usual size, bps", round(1e4 * float(e.abs().stack().median()), 1))
