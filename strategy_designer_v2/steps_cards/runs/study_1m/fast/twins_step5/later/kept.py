"""later.py's table again on the kept books with the t WITHOUT A GRID (bets.py; checker C's finding; asked by the study session, 2026-12-25), and with the common records made whole (work 19).   VENV_PYTHON later/kept.py -> kept.json, kept.md
Same dates, same question, same errors, same mark (IT PICKS: STRICT less OWN ONLY 2 errors above 0 from the end of 2021 and the sign at two of three other dates). STRICT = the form at 2 or more; OWN ONLY = the plan's own kind passes, STRICT does not.
EXPECTED, written before: a noisy t weakens a link, so the grid may have hidden one; but the way the books were kept pushes it below 0 whatever the t. So IT PICKS: no, with A and with B; STRICT less OWN ONLY between -0.15 and +0.10. Rank links at the end of 2021, common: A -0.20, B -0.15 (grid: -0.15), further from 0 rather than nearer for A. Past Sharpe unchanged at 0.5 within 0.05.
VARIANTS: A and B are the reading (2); average and slope without a grid are shown (2); x 4 dates x 2 samples.
Why this can't leak: as later.py; the t of a date read windows ended by it."""
import later as Z; from later import *
K = ("A", "B", "avg", "slp", "sized", "own", "past Sharpe"); Z.KT = K
def main():
    O, md = {}, []
    for kind in ("common", "own"):
        B = load(kind); T = {}
        for k, o in B:
            f = C / "bets" / kind / (hashlib.md5(k.encode()).hexdigest() + ".pkl")
            if f.exists(): T[k] = pd.read_pickle(f)["t"]
        for D in DATES:
            d, X = reading(B, D); d = d[d.key.isin(T)].reset_index(drop=True)
            for f in ("A", "B", "avg", "slp"): d[f] = [T[k][D][f] for k in d.key]
            d = d[d.A.notna() & d.B.notna()].reset_index(drop=True)
            for f in ("A", "B", "sized"):
                d["group"] = np.where(d[f] >= 2, "STRICT", np.where(d.own >= 2, "OWN ONLY", "NEITHER")); O[f"{kind} {D[:4]} {f}"] = {"books": len(d), "holed": int(d.holed.sum()), **table(d, X)}
            if D == DATES[0]: O[f"{kind}: books changing side of 2 against the grid"] = {f: int(((d[f] >= 2) != (d.sized >= 2)).sum()) for f in ("A", "B")}
    for kind in ("common", "own"):
        md += [f"\n**{kind} records** (later net Sharpe; error)", "| | " + " | ".join(f"end {D[:4]}" for D in DATES) + " |", "|---" * 5 + "|"]
        for f in ("A", "B", "sized"):
            for r in ("STRICT", "OWN ONLY", "NEITHER", "STRICT less OWN ONLY", "STRICT: books, families, holed"): md.append(f"| {f}: {r} | " + " | ".join(str(O[f'{kind} {D[:4]} {f}'][r]) for D in DATES) + " |")
        for t in K: md.append(f"| link {t} | " + " | ".join(str(O[f'{kind} {D[:4]} A'][f'link {t}']) for D in DATES) + " |")
    for f in ("A", "B"): v = [O[f"common {D[:4]} {f}"]["STRICT less OWN ONLY"] for D in DATES]; md.append(f"- IT PICKS, {f}: {v[0][0] >= 2 * v[0][1] and sum(x[0] > 0 for x in v[1:]) >= 2}")
    md.append(str({k: v for k, v in O.items() if "changing" in k})); (L / "kept.json").write_text(json.dumps(O, default=str) + "\n"); (L / "kept.md").write_text("\n".join(md) + "\n"); print("\n".join(md))
if __name__ == "__main__": main()
