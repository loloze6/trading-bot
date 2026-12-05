"""Per coin of a record's run.md: windows run, trades, net return (each window's net return %, summed and compounded),
for the after record (and the before one when given). Usage: per_coin.py KEYS_JSON BEFORE_DIR"""
import json, re, sys
from pathlib import Path
STEPS = Path("/home/user/trading-bot/strategy_designer_v2/steps_cards")
keys, before = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2])
NEW = "ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE".split()

def parse(md):
    out, cur = {}, None
    for line in md.read_text().splitlines():
        m = re.match(r"- (\w+USD): (\d+) of (\d+) windows run", line)
        if m: cur = m.group(1); out[cur] = {"windows": int(m.group(2)), "rows": []}; continue
        m = re.match(r"\| (w\d+) \| (\d+) \| [^|]* \| ([-\d.]+) \|", line)
        if m and cur: out[cur]["rows"].append((m.group(1), int(m.group(2)), float(m.group(3))))
    res = {}
    for c, d in out.items():
        comp = 1.0
        for _, _, r in d["rows"]: comp *= 1 + r / 100
        res[c] = {"windows": d["windows"], "trades": sum(t for _, t, _ in d["rows"]), "net_sum_pct": round(sum(r for *_, r in d["rows"]), 1),
                  "net_compounded_pct": round(100 * (comp - 1), 1), "windows_list": [w for w, *_ in d["rows"]]}
    return res
allres = {}
for k in keys:
    run, rid = k.split("__", 1)
    a = parse(STEPS / "04_backtest" / run / "common" / "backtests" / rid / "run.md")
    b = parse(before / k / "backtests" / "run.md")
    allres[k] = {"after": a, "before": b}
    print(f"\n### {rid[:60]}")
    print("| coin | windows run | trades | net return, windows summed % | compounded % |")
    print("|---|---|---|---|---|")
    for c in NEW:
        x = a.get(c + "USD")
        print(f"| {c} | {x['windows'] if x else 0} | {x['trades'] if x else 0} | {x['net_sum_pct'] if x else '-'} | {x['net_compounded_pct'] if x else '-'} |")
    old = sorted(set(a) & set(b))
    chg = {c: (b[c]["windows"], a[c]["windows"]) for c in old if b[c]["windows"] != a[c]["windows"]}
    print("present coins whose windows changed (before, after):", chg or "none")
json.dump(allres, open(Path(sys.argv[2]).parent / "per_coin.json", "w"), indent=1)
