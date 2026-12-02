"""One variant (operator, 2026-12-02): admission as v7's, plus step 5 confirmed on the candidate's common record
(step 6's answer there not asked). Rules 1 to 5 as in force (update.select). Compared with v7 and strict at equal risk."""
import json, sys
from pathlib import Path
import pandas as pd
from scipy.stats import binom
STEPS = Path("/home/user/trading-bot/strategy_designer_v2/steps_cards")
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); A.FUNC = OUT
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
v7 = json.loads((STEPS / "orchestration/combine/portfolios/v7/portfolio.json").read_text()); keys = v7["candidates"]
ans = {k: json.loads((STEPS / "orchestration/common_record" / rows[k]["run"] / f"{rows[k]['id']}.json").read_text()) for k in keys}
s5 = {k: (ans[k].get("step5") or {}).get("status") for k in keys}; s6 = {k: (ans[k].get("step6") or {}).get("status") for k in keys}
real = [k for k in keys if s5[k] == "confirmed"]
strict = [k for k in real if s6[k] == "profitable enough"]
print("candidates", len(keys), "confirmed on 25 coins", len(real), "strict", len(strict))
C = up.cells(rows, keys)
ib = C[C.in_boxes]
every_box = set(ib.groupby("key")["return"].apply(lambda x: bool((x > 0).all())).loc[lambda x: x].index)
print("candidates earning in every box they are placed in:", len(every_box), "of", ib.key.nunique())
V = {}
for name, ks in (("v7", keys), ("real", real), ("strict", strict), ("v7 + every box", [k for k in keys if k in every_box]),
                 ("real + every box", [k for k in real if k in every_box])):
    _, w, _, _, _ = up.select(ks, rows, c=C); V[name] = w
v7w = {b["key"]: b["weight"] for b in v7["books"]}
assert set(V["v7"]) == set(v7w)
res = {}
for name, w in V.items():
    m = up.measure(w, rows)["this version"]
    p = {"version": name, "books": [{"key": k, "weight": x} for k, x in w.items()], "candidates": keys}
    A.version = lambda v, steps=STEPS, p=p, w=w: (p, rows, dict(w))
    a = A.analyse(name, out_dir=OUT / name)
    per = pd.DataFrame(a["periods"]).set_index("window")
    d, _ = cb.portfolio(w, rows, up.COMMON)
    wday = pd.concat([A.book_coin_days(rows[k])[["day", "w"]] for k in w]).drop_duplicates("day").set_index("day").w
    eq = (1 + d * up.at_fall(d)["scale"]).groupby(wday.reindex(d.index).to_numpy()).prod() - 1
    res[name] = {"w": w, "m": m, "per": per, "eq": eq}
fall = res["v7"]["per"].holding_return < -0.10
for name, r in res.items():
    m = r["m"]; eq = r["eq"]; b = int((eq > res["v7"]["eq"] + 1e-12).sum())
    print(f"{name}: kept {len(r['w'])}, weights {sum(r['w'].values()):.2f}; Sharpe {m['sharpe']:.2f}, yearly {m['yearly']:+.1%}, "
          f"fall {m['worst_fall']:.1%}, at 20% {m['at_worst_fall_20pct']['yearly']:+.1%}; weak {list(r['per'].index[r['per'].weak])}; "
          f"equal risk: falling {eq[fall.reindex(eq.index).values].mean():+.1%}, other {eq[~fall.reindex(eq.index).values].mean():+.1%}; "
          f"beats v7 in {b} of {len(eq)} (p {binom.sf(b-1, len(eq), 0.5):.3f})" + ("" if name == "v7" else ""))
print("real + every box, kept:")
for k, x in sorted(res["real + every box"]["w"].items(), key=lambda t: -t[1]):
    print(f"  {x:.3f} {'v7' if k in v7w else '  '} {s6[k][:4]} {rows[k].get('side')} {k[:80]}")
print("left out of 'real' by every box:", [k[:60] for k in res["real"]["w"] if k not in res["real + every box"]["w"]])
print("entered:", [k[:60] for k in res["real + every box"]["w"] if k not in res["real"]["w"]])
