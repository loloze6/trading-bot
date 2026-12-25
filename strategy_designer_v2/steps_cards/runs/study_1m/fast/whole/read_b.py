"""Work 19, part B: reads B.csv and the 6 measures of step 6, then and now.   VENV_PYTHON -W ignore whole/read_b.py   -> whole/B_reading.md, whole/B_measures.csv
Then: the committed common record (this clone, read only). Now: the copy's result of make_b.py. A REASON changes when the list of failed measures changes, even if the word does not. Why this can't leak: only results already made are read."""
import json
from pathlib import Path
import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; B = pd.read_csv(H / "B.csv"); J = pd.read_csv(H / "jobs.csv").set_index("key"); F = H / "B_measures.csv"
SHORT = {"sharpe_min": "Sharpe", "sharpe_vs_hold_min": "minus holding", "avg_daily_return_min": "day's gain", "leave_one_window_out_sharpe_min": "one window out", "calmar_min": "Calmar", "trade_frequency_min": "trades a day"}
R = pd.read_csv(F) if F.exists() else pd.DataFrame(columns=["key"]); rows = []
def res(k, base): r, i = k.split("__", 1); return json.loads((base / "orchestration/common_record" / r / f"{i}.json").read_text())
COPIES = [Path("/root/whole/lean") / S.relative_to(S.parents[1]), Path("/root/whole/repo") / S.relative_to(S.parents[1])]
for r in B.itertuples():
    if r.key in set(R.key): continue
    o = res(r.key, S); n = next((x for x in (res(r.key, c) for c in COPIES if (c / "orchestration/common_record").exists()) if x["made_utc"] >= "2026-12-25"), None)
    if n is None: print("no new result kept for", r.key); continue
    M, N = ({m["measure"]: m for m in d["step6"]["measures"]} for d in (o, n))
    for m in N.keys() & M.keys(): rows.append({"key": r.key, "measure": m, "then": M[m]["value"], "now": N[m]["value"], "line": N[m]["threshold"], "passed then": M[m]["passed"], "passed now": N[m]["passed"]})
R = pd.concat([R, pd.DataFrame(rows)], ignore_index=True); R.to_csv(F, index=False)
t = ["| # | Strategy | bar | in | windows missing of asked | t then, now | Sharpe then, now | Calmar then, now | step 5 | step 6 | fails then | fails now | reason |", "|" + "---|" * 13]
for i, r in enumerate(B.itertuples(), 1):
    q = R[R.key == r.key].set_index("measure"); f = lambda w: ", ".join(SHORT[m] for m in q.index if not q.loc[m, w]) or "nothing"; a, b = f("passed then"), f("passed now"); y = B.iloc[i - 1]; w = J["in"].get(r.key)
    t.append(f"| {i} | `{r.key.split('__')[1].split('.')[0]}` {r.key.rsplit('_', 2)[-2]} | {r.bar} | {w if isinstance(w, str) else ''} | {J.missing[r.key]} of {r.asked} | {y['t then']:.2f}, {y['t now']:.2f} | {y['Sharpe then']:.2f}, {y['Sharpe now']:.2f} | {y['Calmar then']:.2f}, {y['Calmar now']:.2f} | {y['step5 then'] if y['step5 then'] == y['step5 now'] else y['step5 then'] + ' -> ' + y['step5 now']} | {y['step6 then'] if y['step6 then'] == y['step6 now'] else y['step6 then'] + ' -> ' + y['step6 now']} | {a} | {b} | {'same' if a == b else '**CHANGED**'} |")
p = R.copy(); p["d"] = p.now - p["then"]; u = p.assign(bar=p.key.map(B.set_index("key").bar).where(lambda x: x == "1d", "1h, 4h")).groupby(["bar", "measure"]).d.agg(["size", lambda x: (x > 0).sum(), lambda x: (x < 0).sum(), "mean", "min", "max"]).round(4); u.columns = ["records", "went up", "went down", "mean change", "lowest", "highest"]
v = ["| bar | measure | " + " | ".join(u.columns) + " |", "|" + "---|" * 8] + [f"| {a} | {SHORT[m]} | " + " | ".join(str(z) for z in x) + " |" for (a, m), x in zip(u.index, u.astype(object).to_numpy())]
c = R[R["passed then"] != R["passed now"]]; w = ["| record | measure | then | now | line |", "|---|---|---|---|---|"] + [f"| `{r.key.split('__')[1]}` | {SHORT[r.measure]} | {r.then:.4f} | {r.now:.4f} | {r.line} |" for r in c.itertuples()]
(H / "B_reading.md").write_text("Made by `read_b.py`. Compared: the five measures step 6 has today. The mean daily gain was a sixth one until 2026-11-30 (A18) and is only information now: it is left out of both sides.\n\n**Each record**\n\n" + "\n".join(t) + "\n\n**Measures that crossed their line**\n\n" + "\n".join(w) + "\n\n**Size of the changes, both directions**\n\n" + "\n".join(v) + "\n" + ("\n" + (H / "B_why.md").read_text() if (H / "B_why.md").exists() else "")); print((H / "B_reading.md").read_text())
