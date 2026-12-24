"""How much of the bot's gain is made on coin-months in which one of ITS coins closed at twice its price of the month's start (wherever it ranks by money).   VENV_PYTHON -W ignore later/double/bot_there.py   -> later/double/tables/bot_there.json
Why this can't leak: a description of the bot's finished replay, 2022-01 to 2026-08; "doubled" is known only afterwards."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "held")]; import held as h
PC, PV, *_ = h.tables(); D1 = pd.Timedelta("1D"); b = pd.read_csv(H.parents[1] / "bot_positions_from_2022.csv.gz", parse_dates=["day"]); b["net"] = b.gross - b.traded * 9.5e-4 * .82; b["m"] = b.day.dt.to_period("M").dt.start_time; g = b.groupby(["m", "coin"])[["net", "gross", "traded"]].sum().reset_index(); pr = lambda c: ("1000" if c == "PEPE" else "") + c + "USDT"; kind, top = [], []
for m, c in zip(g.m, g.coin):
    x = PC[pr(c)].loc[m - D1:m + pd.offsets.MonthEnd(0)].ffill()
    if pd.isna(x.iloc[0]): kind.append("no price before"); top.append(np.nan); continue
    q = x / x.iloc[0]; top.append(float(q.max() - 1))
    if q.max() < 2: kind.append("rose 50 to 100 %" if q.max() >= 1.5 else "the others"); continue
    z = q.index[(q >= 2).to_numpy().argmax()]; o = [p for p in (pr(k) for k in g.coin.unique()) if p != pr(c) and pd.notna(PC.at[m - D1, p])]; mk = (PC[o].ffill().loc[z] / PC.loc[m - D1, o]).mean(); kind.append("doubled alone" if np.log(mk) / np.log(q[z]) < 1 / 3 else "doubled with the market")
g["kind"], g["top"] = kind, top; t = g.net.sum(); out = {n: {"coin-months": len(x), "of 100": round(100 * len(x) / len(g), 1), "part of the bot's gain, %": round(100 * x.net.sum() / t, 1), "gain above 0": int((x.net > 0).sum()), "bps a dollar traded, before costs": round(1e4 * x.gross.sum() / x.traded.sum())} for n, x in g.groupby("kind")}; d = g[g.top >= 1]
out["by year, doubled: number, part of that year's gain %"] = {int(y): [int((x.top >= 1).sum()), round(100 * x.net[x.top >= 1].sum() / x.net.sum())] for y, x in g.groupby(g.m.dt.year)}; out["the doublings"] = [f"{r.coin} {str(r.m.date())[:7]} {r.kind[8:]} top {100 * r.top:.0f} % bot {100 * r.net / 25:.2f} points" for r in d.itertuples()]
(H / "tables/bot_there.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, v) for k, v in out.items()]
