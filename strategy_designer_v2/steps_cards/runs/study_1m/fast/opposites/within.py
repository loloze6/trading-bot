"""Part 1 of RUN.md, the addition: the worst coin-months of the day way, if the short were also cut back inside the day. Only the worst are looked at: this says what it saves there, not what it costs elsewhere.   VENV_PYTHON -W ignore opposites/within.py   -> opposites/tables/within.csv
Cut back: at an hour's close where the short has grown by a quarter or more since it was last set, it is brought back to its share, at the next hour's open; and each day at 01:00 as before.   Why this can't leak: acts one hour's open after the close it reads; chooses nothing."""
import pandas as pd, one_coin as o
W = pd.read_csv(o.H / "tables/highs_worst.csv"); A = pd.concat([d for n, d in o.lists()[0].items() if "spot" not in n]).drop_duplicates(["coin", "month"]); PC = o.h.tables()[0]; R = []
for _, w in W.nlargest(20, "day way, worst moment").iterrows():
    z = A[(A.coin.map(o.h.base) == w.coin) & (A.month.astype(str).str[:7] == w.month)].iloc[0]; x = o.hour_file(z.coin, z.month, "perp"); c0 = float(PC.at[z.month - o.D1, z.coin]); out = [w.coin, w.month]
    for cut in (None, 1.25):
        ref, lost, top, n, flag = c0, 0., 0., 0, False
        for t, op, hi, c in zip(x.index, x.o, x.h, x.c):
            if t.hour == 1 or flag: lost += op / ref - 1; ref = op; n += 1
            top = max(top, lost + hi / ref - 1); flag = bool(cut and c / ref >= cut)
        out += [round(100 / 60 * v, 1) for v in (lost + x.c.iloc[-1] / ref - 1, top)] + [n]
    R.append(out)
T = pd.DataFrame(R, columns=["coin", "month", "day way: month end", "worst moment", "resets", "also cut back by the hour: month end", "worst moment ", "resets "]); T.to_csv(o.H / "tables/within.csv", index=False); print("points of the account, one coin in 60"); print(T.to_string(index=False))
