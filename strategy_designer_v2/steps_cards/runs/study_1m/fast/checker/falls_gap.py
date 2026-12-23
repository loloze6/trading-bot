"""Why falls in agitation gives t 4.30 to me and 3.17 to its author on the coins of the time: the same days compared.  CACHE=DIR VENV_PYTHON falls_gap.py    To 2021 only."""
import json, warnings; warnings.filterwarnings("ignore")
import pandas as pd
import falls as A
t = pd.read_csv("../size/falls_top25_daily.csv", index_col=0, parse_dates=True).iloc[:, 0]; X, top = A.hours("TIME25"); w, C = A.pieces(X, top); d = A.day(A.run(w, C, top, fund=False)[0]); a = str(t.index[0].date()); j = pd.concat([d, t], axis=1).fillna(0)[a:"2021-12-31"]; g = j.iloc[:, 0] - j.iloc[:, 1]
out = {"their first day": a, "on their days: my t, their t, correlation": [A.T(j.iloc[:, 0]), A.T(j.iloc[:, 1]), round(float(j.corr().iloc[0, 1]), 3)], "sums %, mine, theirs": [round(100 * float(j.iloc[:, k].sum()), 1) for k in (0, 1)], "by year": {int(y): [A.SH(v.iloc[:, 0]), A.SH(v.iloc[:, 1])] for y, v in j.groupby(j.index.year)}, "largest gaps %": {str(k.date()): [round(100 * float(j.iloc[:, 0][k]), 1), round(100 * float(j.iloc[:, 1][k]), 1)] for k in g.abs().nlargest(8).index}}
A.U.Path(__file__).with_name("falls_gap.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
