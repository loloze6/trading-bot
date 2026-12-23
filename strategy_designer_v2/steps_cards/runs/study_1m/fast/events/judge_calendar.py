"""The written calendar bets on the judge of the brief (fast.py: the 25 research coins, Kraken's hours, 9.5 bps each way, funding), to 2021-12-31.
  /root/venv/bin/python -W ignore events/judge_calendar.py
Bet 20 of RUN.md, unchanged: long every open coin from Friday 08:00 UTC (weekly options expiry) to Saturday 08:00. Bet 18: the same on the month's last Friday only.
Bar (20 variants): t 2.9 after costs; still earning one hour late; Sharpe above 0 in 3 of the years 2018 to 2021.
Why this can't leak: the hour is known years ahead; the position is decided at the close of the 07:00 bar and earns from 08:00."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import fast
def friday(px, month=False, first=8, hours=24):
    i = px["close"].index + pd.Timedelta("1h")          # the moment the bar closes = the moment of decision
    h = (i.dayofweek * 24 + i.hour - (4 * 24 + first)) % 168; on = h < hours; start = i - pd.to_timedelta(h, unit="h")
    if month: on &= (start + pd.Timedelta("7D")).month != start.month
    return px["close"].notna().astype(float).mul(on.astype(float), axis=0)
if __name__ == "__main__":
    px = fast.panel("1h"); fast.HERE = HERE; import shutil
    if not (HERE / "bot_daily.csv.gz").exists(): (HERE / "bot_daily.csv.gz").symlink_to(HERE.parent / "bot_daily.csv.gz")
    fast.judge(friday(px), px, "bet20_friday_expiry"); fast.judge(friday(px, month=True), px, "bet18_monthly_expiry")
    (HERE / "bot_daily.csv.gz").unlink()
