"""The run of the five coins against the committed summaries of the same strategies and coins (04_backtest/<run>/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB/), window by window: trades and net return. Prints counts and gaps, no gain.   VENV_PYTHON -W ignore later/five/against.py   -> tables/against.json
Never opens another group's folder. Why this can't leak: compares two finished runs of days before 2022."""
import json, re; from collections import Counter; from pathlib import Path; import pandas as pd
H = Path(__file__).resolve().parent; T = H / "tables"; R = H.parents[6] / "strategy_designer_v2/steps_cards/04_backtest"; plan = {s["k"]: Path(s["plan"]) for s in json.loads(Path("/root/two/todo.json").read_text())}; S = pd.read_csv(T / "strategies.csv").set_index("strategy"); W = pd.read_csv(T / "windows.csv"); M = pd.read_csv(T / "missing.csv"); tot = Counter(); new, bad, norec, gone = [], [], [], []
for n, r in S.iterrows():
    p = plan[r.key]; f = R / p.parts[1] / "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB/backtests" / p.stem / "run.md"
    if not f.exists(): norec.append(n); continue
    c, a = None, {}
    for l in f.read_text().splitlines():
        if m := re.match(r"- (\w+)USD: ", l): c = m[1]
        if (m := re.match(r"\| w(\d+) \| (\S+) \| \S+ \| (\S+) \|", l)) and c in ("SOL", "UNI", "LINK", "XLM", "SHIB") and int(m[1]) < 19: a[c, f"w{m[1]}"] = (int(m[2]), float(m[3]))
    b = {(x.coin, x.window): (x.trades, x["net return, %"]) for _, x in W[W.strategy == n].iterrows()}; tot["same strategies"] += 1
    for k in a.keys() & b.keys(): tot["in both"] += 1; same = a[k][0] == b[k][0] and abs(a[k][1] - b[k][1]) < 1e-9; tot["identical"] += same; same or bad.append((n, r.bar, *k, a[k], b[k]))
    new += [(n, r.bar, *k) for k in b.keys() - a.keys()]; gone += [(n, r.bar, *k) for k in a.keys() - b.keys()]
out = {**tot, "no committed summary": norec, "only here (missing from the committed record)": len(new), "by bar and coin": {f"{b} {c}": v for (b, c), v in Counter((x[1], x[2]) for x in new).items()}, "strategies with one missing there": len({x[0] for x in new}), "only in the committed record": gone, "different": bad[:40], "how many different": len(bad)}
(T / "against.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print(json.dumps({k: v for k, v in out.items() if k != "different"}, default=str)); print([(x[0], x[1], x[2], x[3], round(x[4][1] - x[5][1], 3)) for x in bad[:12]])
