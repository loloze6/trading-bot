"""Every event of the direction in the common format (BRIEFS.md rule 15), to 2021-12-31, failed bets too, and the SIZE of the moves after the scheduled ones.
  /root/venv/bin/python -W ignore events/share/write_signals.py   -> share/signals/events_<kind>.csv.gz, share/signals/friday.csv.gz, share/scheduled_size.json
events_<kind>: known_at (UTC, the second the notice was published or the coin first traded; not a bar's close), coin, way (that of the bet written in RUN.md), hours (its length). A row with way 0 ends the signal, `hours` after the coin's last
event (an event during another prolongs it); an end can fall in the first days of 2022: it is a clock time, no data. Scheduled dates, for all coins: share/calendar.csv
(known a year ahead where known_ahead is 1).
scheduled_size.json: the average coin's |move| in the 1, 4, 24 hours after the event, RANKED among the same hours of comparable days without such an event: 50 of 100 = nothing special, 100 = always the largest.
Comparable: central bank, inflation, jobs: the same weekday, 8 weeks before and after; expiries (every Friday, so no free Friday): any day within 30. 25 research coins, equal weight, Binance spot. A description, no bet.
Why this can't leak: known_at is a publication time. The ranks are measured over all days to 2021: to use one in a test, measure it on the past only."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent.parent)); import prices as P, study as S, fast; from fast_coins import COINS; from judge_calendar import friday
SG = HERE / "signals"; SG.mkdir(exist_ok=True); H, DAY = S.H, S.DAY
E = S.events()
for k, q in E.groupby("kind"):
    w, h = S.MAIN[k]; lag = 60 if h.startswith("61m") else 0; f = "events_" + k.split(" ", 1)[1].replace(",", "").replace(" ", "_"); q = q[q.t + lag * 60_000 < P.LAST]
    n = int(h.split("+")[1][:-1]); d = pd.DataFrame({"known_at": pd.to_datetime(q.t + lag * 60_000, unit="ms"), "coin": q.coin, "way": w, "hours": n}).drop_duplicates().sort_values(["coin", "known_at"])
    end = d.known_at + pd.Timedelta(hours=n); nxt = d.groupby("coin").known_at.shift(-1); z = d.assign(known_at=end, way=0)[~(nxt <= end)]     # the 0 that ends it; none while the coin's next event is already on
    pd.concat([d, z]).sort_values(["known_at", "coin"], kind="stable").to_csv(SG / f"{f}.csv.gz", index=False); print(f, len(q), end=" | ")
px = fast.panel("1h"); print("friday", fast.share_signal("friday", friday(px), px, 24, folder=HERE))
f = SG / "friday.csv.gz"; d = pd.read_csv(f, parse_dates=["known_at"]); on = d.groupby("coin").tail(1); on = on[on.way != 0]      # 2021-12-31 was a Friday: the prices stop before that bet ends, on Saturday at 08:00
assert (on.known_at == pd.Timestamp("2021-12-31 08:00")).all(); pd.concat([d, on.assign(way=0, known_at=pd.Timestamp("2022-01-01 08:00"))]).to_csv(f, index=False, float_format="%.5g")
C = pd.read_csv(HERE / "calendar.csv"); C["t"] = pd.to_datetime(C.utc).astype("datetime64[ms]").astype("int64"); C = C[(C.t > P.btc()[0][0] + 130 * DAY) & (C.t < P.LAST - 32 * DAY)]; out = {}
def size(t, h): x = [(P.quarter(c, t), P.quarter(c, t + h * H)) for c in COINS if P.opening(c) and P.opening(c) + 90 * DAY < t]; x = [abs(b / a - 1) for a, b in x if a and b]; return np.mean(x) if x else np.nan
for k in ("fomc", "cpi", "jobs", "expiry_week", "expiry_month"):
    ts = C.t[C.kind == k].tolist(); days = {t // DAY for t in ts}; out[k] = {"cases": len(ts)}
    for h in (1, 4, 24):
        r = []; near = [7 * d for d in range(-8, 9) if d] if k in ("fomc", "cpi", "jobs") else [d for d in range(-30, 31, 3) if d]
        for t in ts:
            x = np.array([size(t + d * DAY, h) for d in near if (t + d * DAY) // DAY not in days and t + d * DAY < P.LAST - 2 * DAY]); x = x[~np.isnan(x)]; v = size(t, h)
            if len(x) >= 5 and not np.isnan(v): r.append(100 * ((x < v).sum() + .5 * (x == v).sum() + .5) / (len(x) + 1))
        out[k][f"{h} h"] = {"rank, 50 = nothing special": round(float(np.mean(r)), 1), "t against 50": round(float((np.mean(r) - 50) / (np.std(r) / len(r) ** .5)), 1), "cases": len(r)}
    print(k, out[k])
(HERE / "scheduled_size.json").write_text(json.dumps(out, indent=1) + "\n")
