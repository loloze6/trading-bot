"""Stage 4's table from the judge's result (stage4_comparison.json): per rule, 2018-2026 at a 20 % fall (one scale),
Sharpe, worst fall, windows above today's (luck); by sub-period at that one scale; the draws.
  python3 runs/night_20261218/portfolio_rule/stage4_table.py [FILE]
Why this cannot leak: it only formats a finished judgement."""
import json, sys
from pathlib import Path
f = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("stage4_comparison.json")
r = json.loads(f.read_text())
PCT = "own tie-break's percentile"
print(f"universe {r['universe']} books; steps {r['steps']}; draws {r['draws']}; {r['seconds']} s")
print("| Rule | held | 2018-2026 at a 20 % fall (Sharpe; worst fall) | windows above today's (luck) | 2018-21 | 2022-25 | 2026 | draws 10/50/90 % | own draw's pct | draws above today's, paired |")
print("|---|---|---|---|---|---|---|---|---|---|")
for n, x in r["rules"].items():
    f_ = x["figures"]; w = f_["2018-2026"]; a = x.get("against today", {})
    ww = a.get("windows_won_2018_2026"); d = x.get("draws_at_20pct_2018_2026", {})
    sub = lambda s: f"{f_[s]['yearly_at_one_scale']:+.1%} (S {f_[s]['sharpe']}; fall {f_[s]['worst_fall_at_one_scale']:.1%})"
    print(f"| {n} | {x['held_mean']} | {w['at_20pct_own_scale']:+.1%} ({w['sharpe']}; 20 %) | "
          + (f"{ww['won']} of {ww['of']} ({ww['luck']:.1%})" if ww else "") + f" | {sub('2018-21')} | {sub('2022-25')} | {sub('2026')} | "
          + (" / ".join(f"{v:+.1%}" for v in d["10/50/90"]) if d else "") + f" | {d.get(PCT, '')} | {a.get('draws_above, paired', '')} |")
for n, x in r["rules"].items():
    a = x.get("against today")
    if a:
        print(n, {k: v for k, v in a.items() if k.startswith("windows_won_2")})
