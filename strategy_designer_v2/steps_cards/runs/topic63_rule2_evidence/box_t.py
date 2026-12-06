import json, sys, math
sys.path.insert(0, "orchestration/combine/helper")
import boxes as bx, update as up, combine as cb
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
p = json.load(open("orchestration/combine/portfolios/v16/portfolio.json"))
want = {}
for l in p["left_out"]:
    if "does not earn" in l:
        k = l.rsplit(": ", 1)[1]; want[k] = "out"
for b in p["books"]: want[b["key"]] = "in"
res = []
for k, st in want.items():
    b = bx.coin_days(up.record_dir(rows[k]))
    b["regime"] = bx.day_regimes(b, up.record_dir(rows[k]), bx.DATA)
    b["next_return"] = b.groupby(["coin", "window"]).value.shift(-1) / b.value - 1
    held = b[b.regime.notna() & (b.position.abs() > 1e-9)].copy()
    held["side"] = held.position.gt(0).map({True: "long", False: "short"})
    n_all = len(held)
    for (reg, side), g in held.groupby(["regime", "side"]):
        if len(g) / n_all < bx.PLACE: continue
        x = g.next_return.dropna(); m, s, n = x.mean(), x.std(), len(x)
        res.append((st, k.split("__")[1][:45], f"{reg} {side}", n, m * 1e4, m / s * math.sqrt(n)))
for r in sorted(res, key=lambda r: r[5]): print("%-3s %-45s %-22s n=%5d mean=%+7.2f bp t=%+5.2f" % r)
