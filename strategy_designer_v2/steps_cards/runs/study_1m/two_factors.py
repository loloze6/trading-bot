"""The bot's gain a day as its two factors: net gain a dollar traded x dollars traded a day / account. For the 20:00 report of 2026-12-24.
Positions of the replay unchanged, each coin's and year's own cost (cost_by_year.py), funding in, sized to a 20 % worst fall.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/two_factors.py
Why this can't leak: a reading of what was done, nothing is chosen."""
import contextlib, io, json
with contextlib.redirect_stdout(io.StringIO()):
    from cost_by_year import *
c = own(small); d = book(c); size = T.line(d)["size"]
t = (x.traded * T.SENT).groupby([x.day, x.coin]).sum().groupby(level=0).mean(); g = x.gross.groupby([x.day, x.coin]).sum().groupby(level=0).mean()
P = {"2022-01 to 2026-08": slice("2022", "2026"), "2025-01 to 2026-08": slice("2025", "2026")} | {str(y): slice(str(y), str(y)) for y in Y}; out = {"size": size}
for n, s in P.items():
    out[n] = {"gain a day, %": round(float(d[s].mean() * size * 100), 3), "before costs, bps a dollar": round(float(g[s].sum() / t[s].sum() * 1e4), 1), "net bps a dollar": round(float(d[s].sum() / t[s].sum() * 1e4), 1), "traded a day, % of the account": round(float(t[s].mean() * size * 100), 1)}
    print(n, out[n])
print("size", size); (HERE / "two_factors.json").write_text(json.dumps(out, indent=1) + "\n")
