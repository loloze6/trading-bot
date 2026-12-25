"""WHAT IS LEFT OF THE GROWN IDEAS' t AFTER 2021, BY HOW MUCH THEIR CHOICE SAW OF THOSE YEARS; and their money. Asked by the study session, 2026-12-25 19:32 Paris, after the level table (children 0.54 a year to 2021, 0.36 after).   VENV_PYTHON later/grown.py   -> grown.json, grown.csv
INFORMATION, NO MARK. Books: the drawn ones of both draws, as in reading2.py's level table (children and patterns; briefs beside). READ BEFORE: that whole table, its split by the day the run entered included. Not read before: anything by root, by parent's verdict, or by year.
WHO SAW WHAT: step 7 looked at every year before 2026-11-24 and at 2018 to 2021 only since; step 5's verdict on the parent, on all years, reached step 7 in both. So three things are read for each grown book:
  root  = the first idea of its line: from the idea's `backtest:` (a child) or the backtest named in `source:` (a pattern), parent after parent, to an idea without one. Its day = the first commit of the earliest run holding its idea file (runs_born.csv). Before 2026-11-24, or after; that day itself and unknown days are told as "not known".
  parent's verdict = the status in the result.json of that parent backtest, in the run where this idea was first written, else in the earliest run that has one. CONFIRMED, or not.
  SAW THE LEAST of 2022 on = root after 2026-11-24 AND parent not confirmed: no step looked at those years in a figure, and the verdict that covers them did not say yes. Still not clean: "inconclusive" or "refused" says something of them too, and the briefs' writers knew those years.
FIGURES: A per root of a year to 2021 and after (mean, error: families drawn again 1,000 times). NET: the book's Sharpe at the measured cost (reading.py's later_net), 2022 to 2026-08-31 and each calendar year (200 days at least), mean over books, error the same way, and how many books are above 0. The error by families does not hold the luck of a year: every book shares it.
EXPECTED, before: root before 0.42, root after 0.28; parent confirmed 0.50, not 0.32; saw the least 0.25 (0.10), some 15 books. Net 2022 to 2026: children +0.1, patterns +0.2, briefs -0.35; saw the least -0.1. By year: 2022 the worst, 2023 and 2024 the best.
Why this can't leak: nothing is chosen here; the labels come from the idea files and verdicts, the figures from records already read; no day after 2026-08-31."""
import sys; from reading2 import *
def files():
    I, V = {}, {}
    for f in subprocess.run(["git", "ls-files", "02_ideation", "07*", "05_verification"], cwd=S, capture_output=True, text=True).stdout.split("\n"):
        p = Path(f)
        if "/ideas/" in f and f.endswith(".md"): I.setdefault(p.stem, []).append(p)
        elif "/verdicts/" in f and p.name == "result.json": V.setdefault(p.parent.name, []).append(p)
    return I, V
BORN = pd.read_csv(L / "runs_born.csv").set_index("run").first_commit.dropna().to_dict(); day = lambda p: BORN.get(p.parts[1], "9999")
def parent(f): t = (S / f).read_text().split("---")[1]; m = re.search(r"^backtest: (\S+)", t, re.M) or re.search(r"^source:.*?backtest (\S+)", t, re.M); return m and m[1]
bare = lambda i: re.sub(r"_(1h|4h|1d)$", "", i)
def line(k, I, V):
    run, i = k.split("__", 1); fs = I[bare(i)]; f = min(fs, key=lambda p: (day(p), p.parts[1] != run)); p = parent(f); o = {"written": day(f), "parent": p}
    v = V.get(p, []); same = [x for x in v if x.parts[1] == f.parts[1]]; v = same or sorted(v, key=day); o["verdict"] = js(S / v[0])["status"] if v else None; n = 0; seen = set()
    while p and bare(p) in I and p not in seen: seen.add(p); n += 1; f = min(I[bare(p)], key=day); p = parent(f)
    return {**o, "root": f.stem, "root day": day(f), "steps": n, "chain ends at a missing file": bool(p)}
def main3():
    I, V = files(); R = []
    for sample in ("1", "2"):
        for q in pd.read_csv(L / f"draw{'' if sample == '1' else '2'}.csv").to_dict("records"):
            m = L / ("made" + ("" if sample == "1" else "2")); nn = f"{int(q['n']):03d}"; k = f"{q['run']}__{q['id']}"; s = later_net(pd.read_csv(m / f"{nn}.days.csv.gz", parse_dates=["day"]))[0].n[pd.Timestamp("2022-01-01"):"2026-08-31"]
            y = {str(a): float(b.mean() / b.std() * 365 ** .5) if len(b) >= 200 and b.std() > 0 else np.nan for a, b in s.groupby(s.index.year)}; R.append({"key": k, "family": fam(k), "a year to 2021": level(m / f"{nn}.bets.csv.gz")[1], "a year after": level(m / f"{nn}.after.csv.gz")[1], "net": sh(s) if len(s) >= 250 and s.std() > 0 else np.nan, **y})
    d = pd.DataFrame(R).drop_duplicates("key"); d["kind"] = kinds(d.key); d = d.reset_index(drop=True); g = d.kind != "brief"; X = pd.DataFrame([line(k, I, V) if z else {} for k, z in zip(d.key, g)]); d = pd.concat([d, X], axis=1); ok = d["a year to 2021"].notna() & d["a year after"].notna()
    d["family"] = np.where(g, d.root, d.family); d["root is"] = np.where(d["root day"] < "2026-11-24", "before", np.where((d["root day"] > "2026-11-24") & (d["root day"] < "9999"), "after", "not known")); conf = d.verdict == "confirmed"; ys = [str(y) for y in range(2022, 2027)]; rg = np.random.default_rng(0)
    def tab(q):
        o = {"books": len(q), "families": int(q.family.nunique())}
        if len(q) < 3: return o
        fs = [np.flatnonzero(q.family == z) for z in q.family.unique()]; c = ["a year to 2021", "a year after", "net"] + ys; v = q[c].to_numpy(float); B = np.array([np.nanmean(v[np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])], 0) for _ in range(1000)]); mu = np.nanmean(v, 0); return {**o, **{a: f"{x:+.2f} ({e:.2f})" for a, x, e in zip(c, mu, np.nanstd(B, 0))}, "net above 0": f"{int((q.net > 0).sum())} of {int(q.net.notna().sum())}"}
    e = d[ok & g]; c = conf[ok & g]; r = e["root is"]; late = (e["root day"] == "2026-11-24") | (e["root day"] == "9999")
    O = {"verdicts of the parents": e.verdict.value_counts(dropna=False).to_dict(), "chains that end at a missing file": int(e["chain ends at a missing file"].sum()), "tables": {"brief": tab(d[ok & ~g]), "grown, all": tab(e), "child": tab(e[e.kind == "child"]), "pattern": tab(e[e.kind == "pattern"]), "root before": tab(e[r == "before"]), "root after": tab(e[r == "after"]), "root not known": tab(e[r == "not known"]), "parent confirmed": tab(e[c]), "parent not confirmed": tab(e[~c]), "root before, parent confirmed": tab(e[(r == "before") & c]), "root before, parent not": tab(e[(r == "before") & ~c]), "root after, parent confirmed": tab(e[(r == "after") & c]), "SAW THE LEAST: root after, parent not": tab(e[(r == "after") & ~c]), "saw the least, root on the 24th or later (checker's dates)": tab(e[((r == "after") | late) & ~c])}}
    d.round(4).to_csv(L / "grown.csv", index=False); s = json.dumps(O, indent=1, default=str); (L / "grown.json").write_text(s + "\n"); print(s)
if __name__ == "__main__": main3()
# Changed after the first run: 2026 came out empty (sh asks for 250 days, 2026 has 243): its formula is written out for the years; no other figure moves.
# Changed on 2026-12-25 after the main checker (CHECKS.md part 39): a family is the TRUE root's (a pattern's own number is no new family), by its full name, since numbers were used again across runs; one line added with the roots of 2026-11-24 itself and of unknown day, which GitHub dates 24 November to 3 December.
