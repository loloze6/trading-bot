"""THE SECOND READING: does the t say something on ideas FROM A BRIEF? (asked by the study session, 2026-12-25)   VENV_PYTHON later/reading2.py   -> sample2.json, sample2.csv
COMMITTED BEFORE THE DRAW IS RUN AND BEFORE ANY OF THE 80 ANSWERS IS OPENED. Read ONCE, when the four machines are done.
WHOM: the 80 of draw2.csv alone: books all of whose names come from a brief (the idea file's `source:` line names no backtest), one a brief, equal weight. None was used before.
THE ONE QUESTION, ONE MEASURE, ONE MARK: A's rank link (every bar with a forecast, sized, no grid, windows ended by 2021-12-31) with the book's net Sharpe from 2022-01-01 to 2026-08-31. SEEN from 2.6 errors; error = the larger of families drawn again and later months drawn again (500 each), as in reading.py.
WHAT DECIDES THE WORDING, if A alone is SEEN: the same link with the ranks of the past cost a day and of the past share held long taken out of both. Under 2 errors, the words are "SIDE AND COST", not "the t says". At 2 or more: "the t says something on ideas from a brief".
IF NOT SEEN: "at most small" if value + 2 errors < 0.2, else "too small to see here". Never "nothing".
POWER: of 80, about 69 can be read (86 of 100 last time); error about 0.12; SEEN needs about 0.31. A true link of 0.3 is seen about 1 time in 2, 0.4 about 3 in 4, 0.5 about 19 in 20.
INFORMATION, no mark: past Sharpe; the plan's own t; the 65 grown children drawn at random (sample.csv) beside; the link with the 11 brief ideas of the first draw added.
THE LEVEL (information, one table): the t of ideas born from past results is high to 2021 (1.5 to 1.8 against 0.05). HOW MUCH IS LEFT ON THE YEARS THAT DID NOT CHOOSE THEM? A to 2021 against A on the windows after 2021 (bets.py after), by kind: brief, pattern, child. A t grows with the root of the days, so both are told per root of a year (t / root(days / 365)) and as t. DRAWN BOOKS ONLY are the table's word (the recorded were kept on all years, 2022 on included: shown beside, not read). Error of a mean: families drawn again.
  Which years chose them: step 7 looks at 2018 to 2021 only since 2026-11-24 (common/explore_and_check.md); before, at every year; and it always reads the parent's verdict on all years. So the years after 2021 are not clean for the grown ones: what is left is, if anything, too high. The grown are also split by the day their run entered the repository: before 2026-11-24, or after (that day itself, 7 runs, left out).
EXPECTED, written before: A's link +0.35 (0.12), so hinted or just seen; with side and cost out +0.15, under 2 errors. Past Sharpe +0.55. The plan's own t +0.2. The children stay near 0. LEVEL per root of a year, drawn: children 0.65 to 2021, 0.25 after; patterns 0.75, 0.3; briefs 0.0, 0.0.
SEEN BEFORE THE COMMIT, by trying the program: the recorded books' level (per root of a year, children 0.81 then 0.59, patterns 0.86 then 0.42). The expectations above were written before it and are not changed; the drawn books' level after 2021 was not seen.
Left out: no 30 case days or no 250 days before 2022, as in reading.py; counted. A plan that failed is counted and not replaced.
STILL NOT CLEAN: briefs too were written by people and models who knew these years, the later ones after reading earlier results.
Why this can't leak: the measures read windows ended by 2021-12-31; the days after are only the outcome; none after 2026-08-31."""
import sys; from reading import *; from first import kinds; import subprocess
def one(q, sample):
    m = L / ("made" + sample); nn = f"{int(q['n']):03d}"; k = f"{q['run']}__{q['id']}"
    if not (m / f"{nn}.json").exists(): return None, None, "not made"
    e = js(m / f"{nn}.json"); E = e["early"]; x = pd.read_csv(m / f"{nn}.cases.csv.gz"); s, lg = later_net(pd.read_csv(m / f"{nn}.days.csv.gz", parse_dates=["day"])); t = (S / "03_test_plan" / q["run"] / "plans" / f"{q['id']}.md").read_text(); crit = t[t.index("Criterion:"):] if "Criterion:" in t else t; mm = (re.search(r"Main measure: (.*)", crit) or [0, ""])[1].lower(); v = E.get("main_measure") or {}; words = (mm + " " + str(E.get("reading")) + str(v.get("name")) + str(v.get("statistic"))).lower()
    o = {"x": x, "s": s, "kind": "slope" if ("slope" in mm or "regress" in mm) else "sized" if re.search(r"weight|forecast ?/ ?10|size", mm) else "average", "pooled": bool(re.search(r"cluster|same day|one day|by day|per day|a day|each day|of the day", words))}
    r, a = row(k, o, 1., lg, ng=nogrid(pd.read_csv(m / f"{nn}.bets.csv.gz", index_col=0))); return (r and {**r, "early": E["status"]}), a, None if r else "too few cases or days"
def level(f):      # t and t per root of a year of A in a daily file
    K = pd.read_csv(f, index_col=0) if f.exists() else pd.DataFrame(columns=["A"]); K = K[["A"]].astype(float); return (np.nan, np.nan) if (K.A != 0).sum() < 30 or not K.A.std() > 0 else (float(K.A.mean() / K.A.std() * len(K) ** .5), float(K.A.mean() / K.A.std() * 365 ** .5))
def born(keys):      # the day the idea's run entered the repository (runs_born.csv, from GitHub's history: the copy here is cut short)
    T = pd.read_csv(L / "runs_born.csv").set_index("run").first_commit.dropna().to_dict(); return [T.get(k.split("__", 1)[0]) for k in keys]
def says(v): x, e = v[0], max(v[1:]); return {"link": round(x, 2), "error": round(e, 2), "by family": round(v[1], 2), "by month": round(v[2], 2), "in errors": round(x / e, 1)}
def main2():
    R, X, lost, lv = [], {}, [], []
    for sample in ("2", ""):
        for q in pd.read_csv(L / f"draw{sample}.csv").to_dict("records"):
            k = f"{q['run']}__{q['id']}"; m = L / ("made" + sample); nn = f"{int(q['n']):03d}"; t0, y0 = level(m / f"{nn}.bets.csv.gz"); t1, y1 = level(m / f"{nn}.after.csv.gz"); lv.append({"key": k, "family": fam(k), "draw": sample or "1", "t to 2021": t0, "a year to 2021": y0, "t after": t1, "a year after": y1})
            r, a, why = one(q, sample)
            if why: lost.append([sample or "1", k, why])
            else: R.append({**r, "draw": sample or "1"}); X[k] = a.n
    d = pd.DataFrame(R); d["kind"] = kinds(d.key); X = pd.DataFrame(X); V = pd.DataFrame(lv); V["kind"] = kinds(V.key); V["born"] = born(V.key); n = d[d.draw == "2"].reset_index(drop=True); O = {"books read, of 80": len(n), "families": int(n.family.nunique()), "left out": [z for z in lost if z[0] == "2"], "kinds of the 80 (all brief)": n.kind.value_counts().to_dict()}
    e = errors(n, X, ("A",)); o = says(e["A"]); z = says(errors(n, X, ("A",), Z=("cost", "long"))["A"]); x, er = e["A"][0], max(e["A"][1:]); zz = z["in errors"] >= 2
    O["THE QUESTION: A's link on the new ideas from a brief"] = {**o, "says": ("SEEN: the t says something on ideas from a brief" if zz else "SEEN, BUT SIDE AND COST") if x >= 2.6 * er else "below 0" if x <= -2 * er else "at most small" if x + 2 * er < .2 else "too small to see here" if x < 2 * er else "hinted, not seen"}; O["A with side and cost out (decides the wording)"] = z
    I = {"past Sharpe": says(errors(n, X, ("past Sharpe",))["past Sharpe"]), "the plan's own t": says(errors(n, X, ("own",))["own"])}; c = d[(d.draw == "1") & (d.kind == "child")].reset_index(drop=True); I["A, the drawn children"] = says(errors(c, X, ("A",))["A"]); b = d[d.kind == "brief"].drop_duplicates("key").reset_index(drop=True); I["A, with the brief ideas of the first draw"] = {**says(errors(b, X, ("A",))["A"]), "books": len(b)}; I["A to 2021, mean and spread"] = [round(float(n.A.mean()), 2), round(float(n.A.std()), 2)]; I["later net Sharpe, mean"] = round(float(n["later net"].mean()), 2); I["confirmed at the end of 2021: how many, their later net Sharpe, the others'"] = [int((n.early == "confirmed").sum()), *(round(float(n[j]["later net"].mean()), 2) for j in (n.early == "confirmed", n.early != "confirmed"))]; O["information"] = I
    W = []
    for f in sorted((C / "bets/common").glob("*.pkl")):
        z = pd.read_pickle(f); k = z["key"]; run, i = k.split("__", 1); h = LB.horizon((S / js(S / "orchestration/common_record" / run / f"{i}.json")["plan"]).read_text()); W.append((k, run, i, h))
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex: T = list(ex.map(rec_level, W))
    U = pd.DataFrame(T, columns=["key", "t to 2021", "a year to 2021", "t after", "a year after"]); U["family"] = U.key.map(fam); U["kind"] = kinds(U.key); U["born"] = born(U.key); U["draw"] = "recorded"; rg = np.random.default_rng(0)
    def tab(q):
        q = q.dropna(subset=["a year to 2021", "a year after"]); fs = [np.flatnonzero(q.family == z) for z in q.family.unique()]; cols = ["t to 2021", "t after", "a year to 2021", "a year after"]; v = q[cols].to_numpy(float)
        if len(q) < 3: return {"books": len(q)}
        B = np.array([v[np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])].mean(0) for _ in range(1000)]); mu = v.mean(0); return {"books": len(q), **{c: [round(float(a), 2), round(float(b), 2)] for c, a, b in zip(cols, mu, B.std(0))}, "fall a year": [round(float(mu[2] - mu[3]), 2), round(float((B[:, 2] - B[:, 3]).std()), 2)]}
    P = V.drop_duplicates("key"); O["THE LEVEL, drawn books (mean, error)"] = {**{k: tab(P[P.kind == k]) for k in ("brief", "pattern", "child")}, "grown, idea written before 2026-11-24": tab(P[(P.kind != "brief") & (P.born < "2026-11-24")]), "grown, since": tab(P[(P.kind != "brief") & (P.born > "2026-11-24")])}; O["the level, recorded books (kept on all years: not read)"] = {k: tab(U[U.kind == k]) for k in ("brief", "pattern", "child")}
    pd.concat([d.round(4).assign(table="link"), pd.concat([P, U]).round(4).assign(table="level")]).to_csv(L / "sample2.csv", index=False); s = json.dumps(O, indent=1, default=str); (L / "sample2.json").write_text(s + "\n"); print(s)
def rec_level(a):
    k, run, i, h = a; b = i.rsplit("_", 1)[1]; p = S / "04_backtest" / run / "common/backtests" / i; f = lambda K: (np.nan, np.nan) if K is None or (K.A != 0).sum() < 30 or not K.A.std() > 0 else (float(K.A.mean() / K.A.std() * len(K) ** .5), float(K.A.mean() / K.A.std() * 365 ** .5)); return (k, *f(LB.daily(p, b, h, (END,))[END]), *f(LB.daily(p, b, h, (None,), since=END)[None]))
if __name__ == "__main__": main2()
