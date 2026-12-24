"""Dig 15, families: which family each of the 573 daily ideas belongs to, from what its RULE says.   VENV_PYTHON families/assign.py   -> families/families.csv
READ: the plan of each idea (03_test_plan/*/plans/<idea>.md): its Situation, Comparison, Outcome and Side; where in doubt its Forecast. One by one, no result opened, the idea's name not used.
THE FAMILY IS WHAT DECIDES THE SIDE:
 follows = long after a rise or near a high, short after a fall or near a low; also a rule on volume, width or calm that acts only after a rise (long) or only after a fall (short)
 buys a fall = long after a fall or a close near the day's low, or in a fallen market;   sells a rise = short after a rise or a close near the day's high, or in a risen market
 against both = goes against the last move both ways;   weekday = acts on named days;   other = the side comes from volume, width, swing, a learned link, with no move behind it
ONE MECHANICAL RULE after the reading, on the positions held (their sign, never their gain): a "buys a fall" that is short over a tenth of what it holds, or a "sells a rise" that is long over a tenth, is "against both".
The four numbers a line are the idea's place in the sorted list. Hourly and 4-hour ideas are not read one by one: by bar, beside."""
import re, numpy as np, pandas as pd
from pathlib import Path
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[3]
R = """follows: 0-8 10-15 19 22 23 28 29 31 33 34 59 65 66 68-71 74 75 77-88 90-96 98-106 109 110 117 118 126 127 129-134 136-146 151 152 157 173-181 205-213 219-226 233 234 237-264 270 272-274 277 279-281 284 294 296 307 321 323 335-341 345-353 362 378-401 406-412 437 438 447 449 458 462 467-472 477 483-485 489-512 516-526 528 530 532-548 550-556 558 571 572
buys a fall: 9 24 27 32 35 36 61-64 67 73 76 97 120 121 135 153-156 158-168 171 172 182-184 191 202 204 214-218 227 228 236 265 266 268 269 275 276 278 282 283 285-289 291-293 295 297-300 303-306 308-316 318-320 322 324 325 343 344 363 403-405 433-435 439 455 456 459 460 464-466 473 478-482 486-488 513-515 527 529 531 549 561-570
sells a rise: 89 147-150 271 290 301 302 326-334 354-356 366-377 413-432 442-446 448 450-454 559
against both: 16-18 20 21 25 26 58 229-231 267 342 440 441 560
weekday: 37-52 54-57 60 107 185-190 192-201 203 317
other: 30 53 72 108 111-116 119 122-125 128 169 170 232 235 357-361 364 365 402 436 457 461 463 474-476 557"""
def text():
    P = {}
    for f in sorted((STEPS / "03_test_plan").glob("*/plans/*.md")): P.setdefault(f.stem, f)
    return P
if __name__ == "__main__":
    C = pd.read_pickle(Path.home() / "fade_cache/ideas_side_coin.pkl"); ks = sorted(C); fam = {}
    for l in R.splitlines():
        n, z = l.split(": ")
        for q in z.split():
            a, b = (q.split("-") + [q])[:2] if "-" in q else (q, q)
            for i in range(int(a), int(b) + 1):
                assert i not in fam, (i, fam.get(i), n)
                fam[i] = n
    assert set(fam) == set(range(len(ks))), sorted(set(range(len(ks))) - set(fam)); P = text(); O = []
    for i, k in enumerate(ks):
        x = C[k].fillna(0).to_numpy(); up, dn = np.clip(x, 0, None).sum(), np.clip(-x, 0, None).sum(); sh = dn / (up + dn) if up + dn else np.nan; f = fam[i]; g = "against both" if (f == "buys a fall" and sh > .1) or (f == "sells a rise" and sh < .9) else f; t = P[k].read_text(); s = lambda n: re.sub(r"\s+", " ", (re.search(rf"^- {n}:\s*(.*)$", t, re.M) or [0, ""])[1].split("->")[0]).strip()
        O.append({"place": i, "idea": k, "family": g, "read as": f, "short, share of what it holds": round(sh, 2), "brief": (re.match(r"\d+", k) or [""])[0], "first idea": "." not in k.split("_")[0] and k.count(".") == 0, "situation": s("Situation"), "outcome": s("Outcome")})
    O = pd.DataFrame(O); O.to_csv(HERE / "families.csv", index=False); print(O.family.value_counts().to_dict(), "| read as", O["read as"].value_counts().to_dict())
    # check of the reading on prices only: link of the position with the coin's last 1 and 20 days (known at the decision), never with what follows
    import sys; sys.path.insert(0, str(HERE.parent)); import fast; h = pd.concat([fast.panel("1h")["close"], fast.panel("1h", observe=True)["close"]["2022":]]); D = h[h.index.hour == 23].pipe(lambda z: z.set_axis(z.index.normalize())); D = D[~D.index.duplicated()]; V = {}
    for k in ks:
        p = C[k]; c = [z for z in p if z in D]; v = {}
        for n in (1, 5, 20): m = (D[c].shift(1) / D[c].shift(1 + n) - 1).reindex(p.index); a, b = p[c].to_numpy().ravel(), m.to_numpy().ravel(); w = np.isfinite(a) & np.isfinite(b) & (a != 0); v[n] = float((a[w] * np.clip(b[w], -.5, .5)).sum() / (np.abs(a[w]) * np.abs(np.clip(b[w], -.5, .5))).sum()) if w.sum() > 20 else np.nan
        V[k] = v
    V = pd.DataFrame(V).T.reindex(O.idea).reset_index(drop=True); O[["with the last day", "with 5 days", "with 20 days"]] = V.round(2).to_numpy(); print(O.groupby("family")[["with the last day", "with 5 days", "with 20 days"]].median()); pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 90)
    odd = O[((O.family == "follows") & (O[["with the last day", "with 5 days", "with 20 days"]].max(axis=1) < .2)) | (O.family.isin(["buys a fall", "sells a rise", "against both"]) & (O["with the last day"] > -.2))]; print(odd[["place", "family", "with the last day", "with 5 days", "with 20 days", "situation"]].to_string())
