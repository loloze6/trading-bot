"""Iteration 2: the fair base (today's rules, inputs on windows 1-18) and rule 2's bar, judged on windows 19-32.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter2_admission.py

Why this cannot leak: rule 1's boxes, rule 2's t (per box and pooled) and rule 4's correlation are read on windows
1-18 only (frame.py); the kind (step 6 on the book's own research run) and step 5's answer on the common record are
read on the whole record, alike for every variant. The portfolios are judged on windows 19-32.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import combine as cb, boxes as bx  # noqa: E402

W1 = F.W_FIRST
PAY = F.pool(("paying",)); WIDE = F.pool(("paying", "confirmed"))


def pooled_t(k, windows):
    """t of the book's mean next-day return on its coin-days in a position inside its boxes (read on `windows`)."""
    b = F.frame(k); b = b[b.w.isin(windows)]
    r = F.read_book(k, windows); boxes = set(r["boxes"])
    held = b[b.regime.notna() & (b.position.abs() > 1e-9)]
    side = (held.position > 0).map({True: "long", False: "short"})
    m = [(p, s) in boxes for p, s in zip(held.regime, side)]
    return bx.t_of(held.next_ret[m])


def build(keys, windows, kinds, extra=None):
    """Today's rules 1, 2, 4, 5 on `windows`, with an extra admission condition `extra(k)`."""
    adm, boxes = F.admitted(keys, windows, kinds)
    if extra:
        adm = [k for k in adm if extra(k)]
    chosen = []
    for k in adm:
        if not any((sh := set(boxes[o]) & set(boxes[k])) and F.related(o, k, {p for p, _ in sh}, windows) for o in chosen):
            chosen.append(k)
    w, _ = cb.rule5({k: boxes[k] for k in chosen})
    return w


def sign_ok(k, windows):
    r = F.read_book(k, windows)
    return all((x := r["cells"][b]["return"]) is not None and x > 0 for b in r["boxes"])


if __name__ == "__main__":
    out = {}
    T_all = build(PAY, F.W_ALL, ("paying",))
    T18 = build(PAY, W1, ("paying",))
    base = F.portfolio(T18)
    V = {"T_all (today's rules, inputs on all windows = v24)": T_all, "T18 (today's rules, inputs on 1-18): the base": T18,
         "E (T18 + shown to earn in its boxes, t >= 2)": build(PAY, W1, ("paying",), lambda k: (t := pooled_t(k, W1)) is not None and t >= 2),
         "E-wide (E on paying + confirmed)": build(WIDE, W1, ("paying", "confirmed"), lambda k: (t := pooled_t(k, W1)) is not None and t >= 2),
         "S (T18 + every box's sign > 0)": build(PAY, W1, ("paying",), lambda k: sign_ok(k, W1))}
    for n, w in V.items():
        j = F.judge(F.portfolio(w), base); out[n] = {"judge": j, "weights": {F.short(k): round(x, 4) for k, x in sorted(w.items(), key=lambda kv: -kv[1])}}
        print(F.line(n, j, len(w)), flush=True)
    for n, w in V.items():
        print("\n" + n, "| in, not in T18:", [F.short(k) for k in w if k not in T18], "| T18's, not in:", [F.short(k) for k in T18 if k not in w])
    print("\nPooled t on windows 1-18 of T18's books:", {F.short(k): round(pooled_t(k, W1) or 0, 2) for k in T18})
    (Path(__file__).resolve().parent / "iter2_admission.json").write_text(json.dumps(out, indent=1, default=str))
