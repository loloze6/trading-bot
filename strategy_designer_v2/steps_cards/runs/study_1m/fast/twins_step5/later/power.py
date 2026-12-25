"""How large a link can this sample see? Written and run BEFORE any of the 100 answers is opened: on books already read (later.py's), standing in for the new ones.   VENV_PYTHON later/power.py -> power.json"""
from reading import *
R, S_ = {}, {}
for kind in ("common", "own"):
    for k, o in load(kind):
        if kind == "own" and k in R: continue
        r, a = row(k, o, 1.)
        if r: R[k] = {**r, "kind": kind}; S_[k] = a.n
d = pd.DataFrame(R.values()); X = pd.DataFrame(S_); com, ow = d[d.kind == "common"], d[(d.kind == "own")]; O = {"stand-ins": [len(com), len(ow)]}; rg = np.random.default_rng(1); E1, E2 = [], []
for s in range(12):
    q = ow.sample(100, random_state=s).reset_index(drop=True); e = errors(q, X, FIVE, n=150, seed=s); E1.append([max(e[c][1:]) for c in FIVE]); O.setdefault("families in 100", []).append(int(q.family.nunique()))
    p = pd.concat([com, q.assign(weight=17.05)]).drop_duplicates("key").reset_index(drop=True); e = errors(p, X, FIVE, n=150, seed=s); E2.append([max(e[c][1:]) for c in FIVE])
O["error of a link, the 100 alone"] = dict(zip(SHOW, np.round(np.mean(E1, 0), 2))); O["error, every plan by weights"] = dict(zip(SHOW, np.round(np.mean(E2, 0), 2)))
# the later Sharpe is itself a noisy reading of the book's true one: how much of a perfect measure would show
y = d["later net"].dropna(); n = X.notna().sum().median() / 365; noise = 1 / n ** .5; O["later Sharpe: spread, noise of one book, share of the ranks a perfect measure would keep"] = [round(float(y.std()), 2), round(noise, 2), round(float(np.sqrt(max(0, 1 - noise ** 2 / y.var()))), 2)]
print(json.dumps(O, indent=1)); (L / "power.json").write_text(json.dumps(O, indent=1) + "\n")
