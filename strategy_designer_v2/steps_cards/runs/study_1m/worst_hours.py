"""What the positions already held cost the bot in its worst hour and its worst day since 2022 (asked by the design session, 2026-12-24).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/worst_hours.py
Day: the replay at each coin's and year's own cost. Hour: the day's held positions (fast/bot_positions_from_2022.csv.gz) times each hour's move, Kraken Futures' hourly closes
(from each coin's first day there). The 1 h and 4 h strategies' positions are the day's average: rough for them (the check line says by how much). Measured from
close to close: inside an hour it can be deeper. Two sizes: a 20 % worst fall, and the live swing (0.88 % a day). Nothing is chosen, records read after the fact."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE / "fast")]
import fast, traded as T
import cost_by_year as Y
x = Y.x; d = Y.book(Y.own(Y.small)); s20 = T.line(d)["size"]; live = .0088 / d.std(); print("sizes", s20, round(live, 2))
n = x.groupby("day").coin.nunique(); h = x.groupby(["day", "coin"]).held.sum().unstack()
P = {}
for c in h.columns:
    f = HERE / f"../../../../trading-bot/local_data/krakenfutures_{c}USD_price_1h.csv"; q = pd.read_csv(f); q.index = pd.to_datetime(q.iloc[:, 0]); P[c] = q["close"].astype(float)[:"2026-08-31 23:00"]
R = pd.DataFrame(P).pct_change(fill_method=None); D = R.index.normalize(); W = h.reindex(D).set_axis(R.index)
r = (W * R).sum(axis=1, min_count=1) / n.reindex(D).to_numpy(); r = r.dropna()
g = x[x.day >= "2022-07-01"].groupby(["day", "coin"]).gross.sum().groupby(level=0).sum() / n; day = r.groupby(r.index.normalize()).sum(); k = day.index.intersection(g.dropna().index); print("check: link of the hours summed with the day's own gain", round(float(day[k].corr(g[k])), 3))
out = {"link with the days": round(float(day[k].corr(g[k])), 3)}
for name, z in (("20 % worst fall", s20), ("live swing", live)):
    a, b = (r * z).nsmallest(5), (d * z).nsmallest(5); out[name] = {"size": round(float(z), 2), "worst hours, %": {str(i): round(100 * v, 2) for i, v in a.items()}, "worst days, %": {str(i.date()): round(100 * v, 2) for i, v in b.items()}, "2025-10-10 hours, %": {str(i.hour): round(100 * v, 2) for i, v in (r["2025-10-10"] * z).items() if i.hour >= 19}, "2025-10-10, 11 and 12, %": [round(100 * float(d.get(pd.Timestamp(t), np.nan) * z), 2) for t in ("2025-10-10", "2025-10-11", "2025-10-12")]}; print(name, json.dumps(out[name], indent=0))
(HERE / "worst_hours.json").write_text(json.dumps(out, indent=1) + "\n")
