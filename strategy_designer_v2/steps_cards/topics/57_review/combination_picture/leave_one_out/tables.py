"""The tables of results.json (leave_one_out.py) as results.md. VENV_PYTHON tables.py"""
import json, re
from pathlib import Path
import numpy as np
OUT = Path(__file__).resolve().parent
R = json.loads((OUT / "results.json").read_text())

def name(k):
    run, pid = k.split("__", 1)
    head = pid.split("_")[0]; slug = pid.rsplit(".", 1)[-1].split("_", 1)[-1] if "." in head else pid.split("_", 1)[1]
    return f"{run.replace('_run', '')} {head.split('.')[0]} {slug}"

L = ["# Leave-one-out picture: results (runs/COMBINATION_PICTURE_LEAVE_ONE_OUT_RUN.md)", "",
     f"Proof: v7 rebuilt in memory by `update.select` equals its stored weights: {R['proof']['v7_rebuilt_equals_stored']}.", "",
     "Usefulness = the portfolio's yearly return at a 20 % worst fall with the strategy minus without it (points).",
     "Better with = windows of 32 where the portfolio's return at equal risk is larger with it (in brackets: by the window's Sharpe).",
     "Verdict by the bar fixed before: helps 22 or more, hurts 10 or fewer, neutral between.",
     "Weak = change in the count of weak windows (with minus without); falling = change in the mean return at equal risk over the 14 falling-market windows (points).", ""]
for n in ("v7", "strict"):
    P = R[n]; m = P["measures"]
    L += [f"## {n}: {len(P['weights'])} strategies of {P['candidates']} candidates; Sharpe {m['sharpe']:.3f}, worst fall {m['fall']:.1%}, "
          f"yearly at a 20 % fall {m['at20']:+.1%}, weak windows {len(m['weak'])} ({' '.join('w%d' % w for w in m['weak'])}), "
          f"mean falling-window return at equal risk {m['falling_eq']:+.2%}", "",
          "### Alone (common record) and (a) removed alone", "",
          "| Strategy | Weight | Regime named | Side | Step 5 | Step 6 | Sharpe | Calmar | Usefulness (a) | Sharpe change | Worst fall change | Better with (a) | Verdict (a) | Weak | Falling |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in P["strategies"]:
        a = s["a"]
        L.append(f"| {name(s['key'])} | {s['weight']:.3f} | {s['regime']} | {s['side']} | {s['step5']} | {s['step6']} | {s['sharpe']:.2f} | {s['calmar']:.2f} | "
                 f"{a['usefulness']*100:+.1f} | {a['d_sharpe']:+.3f} | {a['d_fall']*100:+.2f} | {a['better_with']} ({a['better_with_sharpe']}) | **{s['verdict']}** | {a['d_weak']:+d} | {a['d_falling_eq']*100:+.2f} |")
    L += ["", "### (b) removed and the rules rerun", "",
          "| Strategy | Usefulness (b) | Better with (b) | Verdict (b) | Entered in its place | Left besides it | Others reweighted |", "|---|---|---|---|---|---|---|"]
    for s in P["strategies"]:
        b = s["b"]
        L.append(f"| {name(s['key'])} | {b['usefulness']*100:+.1f} | {b['better_with']} | {s['b_verdict']} | {'; '.join(name(k) for k in s['b_entered']) or '-'} | "
                 f"{'; '.join(name(k) for k in s['b_left']) or '-'} | {s['b_reweighted']} |")
    L += ["", "### Alone x together (a)", "", "| | helps | neutral | hurts |", "|---|---|---|---|"]
    for pay in (True, False):
        c = [s for s in P["strategies"] if s["paying"] == pay]
        L.append(f"| {'paying alone' if pay else 'not paying alone'} | " + " | ".join(str(sum(s['verdict'] == v for s in c)) for v in ("helps", "neutral", "hurts")) + " |")
    st = P["strategies"]
    u = np.array([s["a"]["usefulness"] for s in st])
    for k in ("sharpe", "calmar"):
        x = np.array([s[k] for s in st])
        L.append(f"\nRank correlation of usefulness (a) with the strategy's own {k}: {np.corrcoef(np.argsort(np.argsort(x)), np.argsort(np.argsort(u)))[0,1]:+.2f} ({len(st)} strategies)")
    sg = sum(np.sign(s["a"]["usefulness"]) != np.sign(s["b"]["usefulness"]) for s in st)
    L.append(f"\n(a) and (b) of opposite sign: {sg} of {len(st)}.\n")
(OUT / "results.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
