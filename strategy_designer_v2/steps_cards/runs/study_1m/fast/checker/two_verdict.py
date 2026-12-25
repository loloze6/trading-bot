"""v28 against v8 over 2022-26, the two books as they are at the live size: 2025-26 from my own run of the 42 strategies on the bot's prices, 2022-24 from the coin-days there are (two_live.py mix).
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore two_verdict.py    -> two_verdict.json
Netted: the MOST trading before 2025, hour by hour from 2025; own costs, Kraken's mark and funding. Written before the 2022-24 figures of the 14 strategies are seen: "switch" is SUPPORTED if v28 less v8 is above 0 by 2 errors at equal swing; "stay" if under 0 by 2 errors; else "no difference shown", the size of what could hide said (2 errors).
Why this can't leak: finished days to 2026-08-31, described."""
import sys; sys.argv.append("mix")
from two_live import *
Z = {"weight there before 2025, of 100": O["weight there before 2025, of 100"]}; M = {v: (lambda x: mat(x.base - x.true * x.c) + mat(x.mark))(coin_days(v, True)) for v in PF}; b = {v: m.mean(axis=1) for v, m in M.items()}
for v in M: Z[v] = {"euros a year on 1,000, error": say(M[v]), "% a year compounded": {p: round(100 * (float((1 + b[v][m]).prod()) ** (365 / int(m.sum())) - 1), 1) for p, m in PER.items()}, "worst fall %": round(100 * float(T.fall(b[v].to_numpy())), 1), "worst fall by year": {str(y): round(100 * float(T.fall(b[v][days.year == y].to_numpy())), 1) for y in Y}, "Sharpe": {p: sh(b[v][m]) for p, m in PER.items()}, "swing a day %": round(100 * float(b[v].std()), 2)}
k = float(b["v8"].std() / b["v28"].std())
for n, q in (("as they are", 1), ("v28 at v8's swing", k)):
    d = (M["v28"] * q).sub(M["v8"], fill_value=0); s = d.mean(axis=1).sort_values(); Z["v28 less v8, " + n] = {"times": round(q, 3), "by period, error": say(d), "without its 10 best days; without 10 best and 10 worst": [round(365e3 * float(s[a:c].mean()), 1) for a, c in ((0, -10), (10, -10))], "coins above 0, of 24": int((d.mean() > 0).sum())}
Z["correlation of the days"] = round(float(b["v8"].corr(b["v28"])), 2); Path(__file__).with_name("two_verdict.json").write_text(json.dumps(Z, indent=1) + "\n")
for n, z in Z.items(): print(n, z if not isinstance(z, dict) else "\n  " + "\n  ".join(f"{x}: {y}" for x, y in z.items()))
