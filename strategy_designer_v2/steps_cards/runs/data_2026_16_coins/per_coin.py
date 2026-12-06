"""Per coin of each book's common record (its run.md), before and after the 2026 hours: windows run, trades,
net return (each window's net return %, summed), and the windows the rerun added (in the after record, not in the
before one) with their summed net return. Usage: per_coin.py KEYS_JSON BEFORE_DIR -> per_coin.json next to this file."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
keys, before = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])


def parse(md):
    out, cur = {}, None
    for line in md.read_text().splitlines():
        m = re.match(r"- (\w+USD): (\d+) of (\d+) windows run", line)
        if m: cur = m.group(1); out[cur] = {"windows": int(m.group(2)), "rows": {}}; continue
        m = re.match(r"\| (w\d+) \| (\d+) \| [^|]* \| ([-\d.]+) \|", line)
        if m and cur: out[cur]["rows"][m.group(1)] = (int(m.group(2)), float(m.group(3)))
    return out


allres = {}
for k in keys:
    run, rid = k.split("__", 1)
    a = parse(STEPS / "04_backtest" / run / "common" / "backtests" / rid / "run.md")
    b = parse(before / k / "backtests" / "run.md")
    res, tot = {}, {"windows": [0, 0], "trades": [0, 0], "net_sum_pct": [0.0, 0.0], "added": 0, "added_trades": 0, "added_net_sum_pct": 0.0}
    for c in sorted(set(a) | set(b)):
        x, y = b.get(c, {"windows": 0, "rows": {}}), a.get(c, {"windows": 0, "rows": {}})
        add = sorted(set(y["rows"]) - set(x["rows"]))
        r = {"windows": [x["windows"], y["windows"]], "trades": [sum(t for t, _ in x["rows"].values()), sum(t for t, _ in y["rows"].values())],
             "net_sum_pct": [round(sum(n for _, n in x["rows"].values()), 2), round(sum(n for _, n in y["rows"].values()), 2)],
             "added": add, "added_trades": sum(y["rows"][w][0] for w in add), "added_net_sum_pct": round(sum(y["rows"][w][1] for w in add), 2),
             "same_windows_changed": [w for w in set(x["rows"]) & set(y["rows"]) if x["rows"][w] != y["rows"][w]]}
        res[c] = r
        for f in ("windows", "trades", "net_sum_pct"):
            tot[f] = [tot[f][0] + r[f][0], tot[f][1] + r[f][1]]
        tot["added"] += len(add); tot["added_trades"] += r["added_trades"]; tot["added_net_sum_pct"] += r["added_net_sum_pct"]
    tot["net_sum_pct"] = [round(v, 2) for v in tot["net_sum_pct"]]; tot["added_net_sum_pct"] = round(tot["added_net_sum_pct"], 2)
    allres[k] = {"coins": res, "total": tot}
    print(f"\n### {rid[:60]}")
    print("| coin | windows | trades | net return, windows summed % | added windows | their trades | their net % | same windows changed |")
    print("|---|---|---|---|---|---|---|---|")
    for c, r in res.items():
        if r["added"] or r["same_windows_changed"] or r["windows"][0] != r["windows"][1]:
            print(f"| {c[:-3]} | {r['windows'][0]} → {r['windows'][1]} | {r['trades'][0]} → {r['trades'][1]} | {r['net_sum_pct'][0]} → {r['net_sum_pct'][1]} | "
                  f"{len(r['added'])} | {r['added_trades']} | {r['added_net_sum_pct']} | {len(r['same_windows_changed'])} |")
    print(f"| all | {tot['windows'][0]} → {tot['windows'][1]} | {tot['trades'][0]} → {tot['trades'][1]} | {tot['net_sum_pct'][0]} → {tot['net_sum_pct'][1]} | "
          f"{tot['added']} | {tot['added_trades']} | {tot['added_net_sum_pct']} | |")
(HERE / "per_coin.json").write_text(json.dumps(allres, indent=1))
