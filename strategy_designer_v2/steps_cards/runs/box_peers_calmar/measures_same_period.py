"""Which measures, known on 2016-2021, tell that a candidate will hurt the portfolio's Calmar in 2022-2026?"""
import sys, json, time, warnings
warnings.filterwarnings("ignore")
ST = "/home/user/trading-bot/strategy_designer_v2/steps_cards"
sys.path[:0] = [ST + "/common", ST + "/reasoning/judge/helper"]
import portfolio_book as pb, judge as jg, pandas as pd, numpy as np
OUT = str(__import__("pathlib").Path(__file__).parent) + "/same_period_"
CUT = pd.Timestamp("2100-01-01")          # the same period: every day, for the measures and the effect
t0 = time.time()
B = pb.Book(538.0, pb.LIVE)
v8 = json.load(open(ST + "/orchestration/combine/portfolios/v8/portfolio.json"))
cands = v8["candidates"]; held = dict(B.weights)
skipped = []
for k in cands:
    if k not in B.R.columns:
        try: jg.join_candidate(B, k)
        except (SystemExit, KeyError) as e: skipped.append((k, str(e)[:80]))
cands = [k for k in cands if k in B.R.columns]
print("candidates", len(cands), "skipped", len(skipped), round(time.time() - t0), "s", flush=True)
# each candidate alone, at the portfolio's multipliers: its daily return
A = pd.DataFrame({k: B.daily({k: 1.0}) for k in cands}).sort_index()
print("alone series", round(time.time() - t0), "s", flush=True)
# coin returns, for the market part
ret = pb.closes(B.coins).pct_change(fill_method=None)
x = ret.stack(); x.index.names = ["day", "coin"]; x.index = x.index.set_levels([x.index.levels[0], x.index.levels[1] + "USD"])
# boxes: each candidate's boxes and its peers (candidates sharing one of its boxes)
bx = pd.read_csv(ST + "/orchestration/combine/portfolios/v8/boxes.csv")
bx = bx[bx.in_boxes]; bx["box"] = bx.regime + " " + bx.box_side
boxes = bx.groupby("key").box.apply(set).to_dict()
peers = {k: [q for q in cands if q != k and boxes.get(q, set()) & boxes.get(k, set())] for k in cands}
U = A[A.index < CUT]
P_eq = U.fillna(0).mean(axis=1)                           # the candidates' own portfolio, known at creation
falls = pb.falls(P_eq, 3); fm = np.zeros(len(P_eq), bool)
for f in falls: fm |= (P_eq.index > pd.Timestamp(f["peak"])) & (P_eq.index <= pd.Timestamp(f["trough"]))
rows = []
for k in cands:
    s = U[k].dropna(); r = B.R[k]; p = B.P[k]
    on = r.notna() & (r.index.get_level_values("day") < CUT); hp = on & (p != 0)
    m = {"key": k, "held": k in held, "bar": k.rsplit("_", 1)[-1]}
    m["days in market %"] = hp[on].mean() * 100 if on.any() else np.nan
    m["gain per day held bp"] = r[hp].mean() * 1e4 if hp.any() else np.nan
    m["gain/swing (Sharpe)"] = s.mean() / s.std() * np.sqrt(365) if s.std() else np.nan
    me = pb.measures(s) if len(s) > 30 else None
    m["own Calmar"] = me["calmar"] if me else np.nan; m["own worst fall %"] = me["worst_fall"] * 100 if me else np.nan
    pe = U[peers[k]].fillna(0).mean(axis=1) if peers[k] else None
    if pe is not None:
        j = pd.concat([s, pe], axis=1).dropna(); j.columns = ["s", "pe"]
        m["moves with box peers"] = j.s.corr(j.pe); d = j[j.pe < 0]; m["moves with peers on down days"] = d.s.corr(d.pe)
    j = pd.concat([U[k].fillna(0), P_eq], axis=1); j.columns = ["s", "P"]
    m["moves with all candidates on down days"] = j[j.P < 0].s.corr(j[j.P < 0].P)
    gain_share = j.s.sum() / j.P.sum(); drop_share = j.s[fm].sum() / j.P[fm].sum()
    m["gains vs drops (my check)"] = gain_share / drop_share if drop_share else np.nan
    jj = pd.concat([p.rename("p"), x.rename("x")], axis=1).dropna(); jj = jj[jj.index.get_level_values("day") < CUT]
    dr = tm = 0.0
    for c, g in jj.groupby(level="coin"):
        dr += g.p.mean() * g.x.mean() * len(g); tm += ((g.p - g.p.mean()) * (g.x - g.x.mean())).mean() * len(g)
    m["market part %"] = dr / (dr + tm) * 100 if (dr + tm) else np.nan
    rows.append(m)
M = pd.DataFrame(rows).set_index("key")
# relative to box peers: the measure minus the median of its peers
for col in ["days in market %", "gain per day held bp", "gain/swing (Sharpe)", "own Calmar", "market part %"]:
    M[col + " vs peers"] = [M.loc[k, col] - M.loc[peers[k], col].median() if peers[k] else np.nan for k in M.index]
print("measures", round(time.time() - t0), "s", flush=True)
# the outcome: the live portfolio's Calmar from 2022 with the candidate (added at 0.1 if not held) minus without
def cal(w):
    d = B.daily(w); return pb.measures(d)["calmar"]
base = cal(held); out = {}
for k in cands:
    if k in held: out[k] = base - cal({q: v for q, v in held.items() if q != k})
    else: out[k] = cal({**held, k: 0.1}) - base
M["Calmar effect"] = pd.Series(out); M["hurts"] = M["Calmar effect"] < 0
M.to_csv(OUT + "measures.csv")
print("outcome", round(time.time() - t0), "s; hurts", int(M.hurts.sum()), "of", len(M), flush=True)
json.dump({"skipped": skipped, "falls_2016_21": falls}, open(OUT + "meta.json", "w"), default=str)
