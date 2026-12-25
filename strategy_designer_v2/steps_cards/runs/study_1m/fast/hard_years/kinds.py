"""Hard years: every plan ever judged by step 5, by kind. Rules in RUN.md.   VENV_PYTHON hard_years/kinds.py   -> tables/kinds.csv (a line a plan), kinds.json
The list is draw.py's (one plan a criterion). Class: common/idea_category.py, from the config, untouched. Side: the idea's own "Side:" line, else common/earlier_idea_sides.json, else "not written".
Why this can't leak: reads configs and answers' names, no gain."""
import json, re, sys, hashlib; from pathlib import Path; import pandas as pd
H = Path(__file__).resolve().parent; S = H.parents[3]; sys.path.insert(0, str(S / "common")); import idea_category as ic
canon = lambda x: {k: canon(v) for k, v in sorted(x.items()) if k not in ("id", "name", "label")} if isinstance(x, dict) else [canon(v) for v in x] if isinstance(x, list) else x
old = json.loads((S / "common/earlier_idea_sides.json").read_text())["ideas"]; ideas = {}
for p in [*S.glob("02_ideation/*_run/ideas/*.md"), *S.glob("07*/*_run/*/ideas/*.md")]:
    m = re.search(r"^(?:- )?\**side\**: *(\w+)", p.read_text(), re.M | re.I); ideas.setdefault(p.stem, None); ideas[p.stem] = ideas[p.stem] or (m and m[1].lower())
R, seen = [], set()
for p in sorted(S.glob("05_verification/*/verdicts/*/result.json")):
    run, i = p.parts[-4], p.parts[-2]; pl = S / "03_test_plan" / run / "plans" / f"{i}.md"; cf = pl.with_name(i + "_config.json")
    if not (pl.exists() and cf.exists()): continue
    t = pl.read_text(); g = lambda k: (re.search(rf"^{k}: (.*)$", t, re.M) or [None, ""])[1]; h = hashlib.sha1(json.dumps(canon(json.loads(cf.read_text()))).encode()).hexdigest()[:12]; key = (h, ", ".join(sorted(g("data-instruments").split(", "))), g("data-period"), t[t.index("Criterion:"):] if "Criterion:" in t else "")
    if key in seen: continue
    seen.add(key); c = ic.category(json.loads(cf.read_text()), g("data-bar")); base = g("idea") or i.rsplit("_", 1)[0]; R.append({"key": f"{run}__{i}", "book": h, "bar": g("data-bar"), "side": ideas.get(base) or old.get(base, {}).get("side") or "not written", **{k: c[k] for k in ic.FIELDS}, "status": json.loads(p.read_text()).get("status")})
d = pd.DataFrame(R); d.to_csv(H / "tables/kinds.csv", index=False); o = {"plans": len(d), "books": int(d.book.nunique())}; n = lambda col, v: int(d[col].fillna("").str.split(" + ", regex=False).map(lambda q: v in q).sum())
o["information: plans that read it (the entry or the regime)"] = {v: n("information", v) for v in ic.INFORMATION}; o["reason to earn: plans"] = {v: n("source_of_return", v) for v in [*ic.SOURCES, ic.NO_SOURCE]}
for c, L in (("compared_with", ic.COMPARED), ("horizon", ic.HORIZONS), ("method", ic.METHODS)): o[c] = {**{v: 0 for v in L}, **d[c].value_counts().to_dict()}
o["signal_form"] = d.signal_form.replace("", "none").value_counts().to_dict(); o["side"] = d.side.value_counts().to_dict(); o["bar"] = d.bar.value_counts().to_dict(); o["the most tried, information x reason x horizon"] = {" | ".join(map(str, k)): int(v) for k, v in d.groupby(["information", "source_of_return", "horizon"]).size().sort_values(ascending=False).head(12).items()}
x = pd.DataFrame({r: {i: int((d.information.str.split(" + ", regex=False).map(lambda q: i in q) & d.source_of_return.str.split(" + ", regex=False).map(lambda q: r in q)).sum()) for i in ic.INFORMATION} for r in ic.SOURCES}); x.to_csv(H / "tables/information_by_reason.csv"); print(x.to_string())
(H / "tables/kinds.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
