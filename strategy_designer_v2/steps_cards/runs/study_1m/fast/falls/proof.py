"""Proof of clock.py at midnight: position here (day D, held to D+1) against the record's (bot_by_strategy: held on D+1 / its weight), the windows where the replay held it.   VENV_PYTHON falls/proof.py"""
import json, sys, numpy as np, pandas as pd
from pathlib import Path
H = Path(__file__).resolve().parent; j = json.loads((H.parent / "bot_held_by_window.json").read_text())["windows"]; X = pd.concat([pd.read_csv(H.parent / f"bot_by_strategy_{k}.csv.gz", parse_dates=["day"]).assign(part=k) for k in ("to_2021", "from_2022")])
for f in sorted((Path.home() / "falls_clock/00").glob("*.pkl")):
    s = f.stem; p = pd.read_pickle(f); p.index = p.index + pd.Timedelta("1D"); x = X[X.strategy == s]; w = pd.concat([pd.Series(v["weights"].get(s, np.nan), pd.date_range(v["from"], v["to"])) for v in j.values()]).dropna(); y = x.assign(rec=x.held / x.day.map(w)).dropna(subset=["rec"]); m = p.stack().rename("here"); m.index.names = ["day", "coin"]; z = y.set_index(["day", "coin"])[["rec", "part"]].join(m, how="left").dropna()
    # days the record leaves out hold nothing: are they 0 here too?
    al = m[m.index.get_level_values(0).isin(w.index)]; rest = al[~al.index.isin(y.set_index(["day", "coin"]).index)]
    print(s, {k: (len(u), "link", round(u.rec.corr(u.here), 4), "gap: middle, 95th", [round(float(q), 4) for q in (u.rec - u.here).abs().quantile([.5, .95])]) for k, u in z.groupby("part")}, "| not in the record", len(rest), "of them held here", int((rest.abs() > 1e-4).sum()))
