"""The judge of one change (`common/change.md`, notion C; card: `reasoning/judge/card.md`).

    VENV_PYTHON reasoning/judge/helper/judge.py CHANGE.json --out RESULT.json [--python VENV_PYTHON]

A change file: {"kind": "add|modify|remove", "portfolio": path or null, "strategies": [keys or short names] or "all",
"modifier": {"name": "...", "setting": value} or null, "candidate": key or null}.
It computes the portfolio without the change and with it at every setting of its band, in one frame (each portfolio
sized as a version with its weights would be: coin factors, correlation factor and size measured again, `sizing.md`;
since 2026-12-10), and gives the verdict: `helps` only if every setting has a higher
return at the accepted fall on all years and on the judge part (from 2022, or the change's `judge_from`).

Why this cannot leak: it reads finished records and daily closes; a modifier's scale of day d uses data known at day
d-1's close (`modifiers.py`, each function's note; `test_judge.py`); add and remove change weights for the whole
history, as the version's own weight rule gives them (rule 5 or equal risk contribution, `weights`; the judge part is
read unchanged, never used to choose).
"""
import argparse, json, sys, time
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
for _p in (STEPS / "common", STEPS / "orchestration" / "combine" / "helper", HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import pinned  # noqa: E402

ACCOUNT = 538.0


# ---- the rules (no data needed: tested by hand) ------------------------------------------------------------------
def rule5(cells, keys):
    """The portfolio's rule 5 on the strategies `keys`, as the portfolio's creation computes it: `combine.boxes_of`
    (each strategy's boxes from rule 1's rows, `update.cells`) then `combine.rule5` (weight = 1 ÷ the largest number of
    the strategies sharing one of its boxes); no copy of the rule here (since 2026-12-11). A strategy with no box gets
    no weight (it is left out); the weights follow the order of `keys`."""
    import combine as cb
    boxes = cb.boxes_of(cells[cells.key.isin(set(keys))])
    return cb.rule5({k: boxes[k] for k in keys if k in boxes})[0]


def weights(cells, keys, rows, version):
    """The weights of the strategies `keys` by the weight rule of the version they come from (2026-12-21: rule 5 for
    brief-order versions such as v8 and v24, equal risk contribution for "distinct_bets" versions such as v27;
    `update.parts_of`, `update.weigh`: no copy of a rule here)."""
    import update as up
    return up.weigh(up.parts_of(version), keys, rows, cells)


def row_helps(row, base):
    """The tests of one setting against none; [] when it helps (change.md, the judge: the return at the accepted fall
    higher on all years and on the judge part; the fall is inside it, through the size)."""
    out = []
    if not row["yearly_accepted_all"] > base["yearly_accepted_all"]:
        out.append(f"return at the accepted fall, all years {row['yearly_accepted_all']} not above {base['yearly_accepted_all']}")
    if not row["yearly_accepted_judge"] > base["yearly_accepted_judge"]:
        out.append(f"return at the accepted fall, judge part {row['yearly_accepted_judge']} not above {base['yearly_accepted_judge']}")
    return out


def verdict(rows, base):
    """`helps` only if every setting helps; else the first setting that fails, with its failed tests."""
    for r in rows:
        failed = row_helps(r, base)
        if failed:
            return "does not help", {"setting": r["setting"], "failed": failed}
    return "helps", "every setting"


def resolve(names, keys, short):
    """Full keys from keys or short names (`portfolio_book.short`)."""
    if names == "all":
        return list(keys)
    out = []
    for n in names:
        hit = [k for k in keys if k == n or short(k) == n]
        if len(hit) != 1:
            raise SystemExit(f"strategy not found once in the portfolio: {n} ({len(hit)} matches)")
        out.append(hit[0])
    return out


# ---- the book with a candidate -------------------------------------------------------------------------------------
def join_candidate(B, key):
    """The candidate's coin-days (its records on the portfolio's coins, `backtest.record_sources`) joined to the book;
    the per-row arrays (coin, multipliers, engine cost, unit) rebuilt on the joined index. Returns its coins."""
    import backtest as bt
    row = B.rows[key]
    parts, seen = [], set()
    for rec, cs in bt.record_sources(row):
        want = [c for c in B.coins if c in cs and c not in seen]
        d = bt.book_days(rec, want) if want else None
        if d is not None:
            seen |= {c[:-3] for c in d.coin.unique()}
            parts.append(d)
    if not parts:
        raise SystemExit(f"no record for the candidate on the portfolio's coins: {key}")
    cd = pd.concat(parts, ignore_index=True).assign(book=key)
    piv = {v: cd.pivot_table(index=["day", "coin"], columns="book", values=v) for v in ("ret", "prev_pos", "turn")}
    ix = B.R.index.union(piv["ret"].index)
    B.R = B.R.reindex(ix).join(piv["ret"].reindex(ix).rename(columns=str))
    B.P = B.P.reindex(ix).fillna(0).join(piv["prev_pos"].reindex(ix).fillna(0).rename(columns=str))
    B.T = B.T.reindex(ix).fillna(0).join(piv["turn"].reindex(ix).fillna(0).rename(columns=str))
    coin = np.asarray(ix.get_level_values("coin").str[:-3])
    cs = B.file["coin_scaling"]
    mult = {c: B.file["size"] * cs["coin_scalar"].get(c + "USD", cs["default_scalar"]) * cs["correlation_factor"] for c in B.coins}
    B.coin = coin
    B.m = np.array([mult[c] for c in coin])
    B.engine = np.array([bt.engine_cost(c) for c in coin])
    closes_ = {c: bt.prev_close(c) for c in set(coin)}
    B.unit = pd.Series([closes_[c].get(d, np.nan) * B.venue[c]["step"] for (d, _), c in zip(ix, coin)], index=ix)
    return sorted(seen)


# ---- one setting ---------------------------------------------------------------------------------------------------
def evaluate(B, w, K, pb, split=None):
    """The measures of one portfolio (weights w, scales K) in the judge's frame (`change.md`, "the frame", since
    2026-12-10): sized as a version with these weights would be: its coin factors, correlation factor and worst fall
    at the factors measured again (`Book.version_factors`, `sizing.md`), its size = the accepted fall ÷ (2 × that
    fall); every measure is read on that sized portfolio. The judge part from `split` (default pb.SPLIT)."""
    split = pb.SPLIT if split is None else pd.Timestamp(split)
    f = B.version_factors(w, K)
    f_all = f["worst_fall_at_the_factors"]
    f_judge = B.version_factors(w, K, split)["worst_fall_at_the_factors"]
    size = pb.ACCEPTED / (2 * f_all)
    V = B.at_factors(f["coin_factor"], f["correlation_factor"])
    V.m = V.m * (size / B.file["size"])
    acc = V.daily(w, K)
    row = {"factors_fall": f_all, "factors_fall_judge": f_judge, "size": round(size, 4),
           "correlation_factor": f["correlation_factor"], "default_coin_factor": f["default_coin_factor"]}
    for span, sel in (("all", acc), ("judge", acc[acc.index >= split])):
        m = pb.measures(sel)
        row[f"calmar_{span}"] = m["calmar"]
        row[f"yearly_{span}"] = m["yearly"]
        row[f"worst_fall_{span}"] = m["worst_fall"]
        row[f"sharpe_{span}"] = m["sharpe"]
        row[f"yearly_accepted_{span}"] = m["yearly"]
    row["falls"] = pb.falls(acc)
    return row


def share(mask, held):
    return round(float(mask.to_numpy().sum() / max(held.to_numpy().sum(), 1)), 4)


def judge(change):
    """The result of one change (a dict, `change.md`, "The result")."""
    import portfolio_book as pb
    import modifiers as md
    t0 = time.time()
    B = pb.Book(ACCOUNT, change.get("portfolio") or pb.LIVE)
    w0 = dict(B.weights)
    keys = list(w0)
    kind = change["kind"]
    res = {"change": dict(change), "frame": {"portfolio": str(B.portfolio), "account": ACCOUNT, "accepted_fall": pb.ACCEPTED,
                                             "file_size": B.file["size"], "judge_from": change.get("judge_from") or str(pb.SPLIT.date())}}
    settings, rule = [None], "no setting: a band of one (change.md)"
    if kind == "modify":
        mod = change["modifier"]
        spec = md.MODIFIERS[mod["name"]]
        targets = resolve(change.get("strategies") or "all", keys, pb.short)
        res["change"]["strategies"] = targets
        settings, rule = md.band(spec["kind"], mod["setting"]), md.RULES[spec["kind"]]
        closes = pb.closes(B.coins)
    elif kind in ("remove", "add"):
        import update as up
        if kind == "remove":
            leaving = resolve(change["strategies"], keys, pb.short)
            res["change"]["strategies"] = leaving
            stay = [k for k in keys if k not in leaving]
            cells = up.cells(B.rows, keys)
            new_keys = stay
        else:
            cand = change["candidate"]
            if cand in keys:
                raise SystemExit(f"the candidate is already held: {cand}")
            res["candidate_coins"] = join_candidate(B, cand)
            cells = up.cells(B.rows, keys + [cand])
            new_keys = keys + [cand]
        version = B.file["research_version"]
        check = weights(cells, keys, B.rows, version)
        res["weights_check"] = {"rule": up.parts_of(version)["weights"], "version": version,
                                "gives_the_files_weights": bool(set(check) == set(w0) and all(abs(check[k] - w0[k]) < 1e-3 for k in w0))}
        w_new = weights(cells, new_keys, B.rows, version)
        if kind == "add" and cand not in w_new:
            res["candidate_note"] = "the candidate has no box (rule 1): the version's weight rule gives it no weight"
    else:
        raise SystemExit(f"unknown kind: {kind}")
    res["band"] = {"setting": (change.get("modifier") or {}).get("setting"), "settings": settings, "rule": rule}
    res["seconds"] = {"load": round(time.time() - t0, 1)}

    held = (B.P != 0) & B.R.notna()
    t = time.time()
    split = change.get("judge_from")
    base = {"setting": "none", **evaluate(B, w0, None, pb, split)}
    res["seconds"]["none"] = round(time.time() - t, 1)
    rows = []
    for s in settings:
        t = time.time()
        if kind == "modify":
            K = spec["fn"](B, closes, s, targets)
            r = {"setting": s, **evaluate(B, w0, K, pb, split)}
            r["acts"] = share((K < 1) & held, held[keys])
        else:
            r = {"setting": s, **evaluate(B, w_new, None, pb, split), "weights": {pb.short(k): round(v, 4) for k, v in w_new.items()}}
            on = [k for k in (leaving if kind == "remove" else [cand]) if k in held.columns]
            r["acts"] = share(held[on], held[keys if kind == "remove" else [k for k in new_keys if k in held.columns]])
        r["helps"] = not row_helps(r, base)
        rows.append(r)
        res["seconds"][f"setting {s}"] = round(time.time() - t, 1)
    res["rows"] = [base] + rows
    res["verdict"], res["decided_by"] = verdict(rows, base)
    res["seconds"]["total"] = round(time.time() - t0, 1)
    return res


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("change")
    a.add_argument("--out", required=True)
    a.add_argument("--python")
    x = a.parse_args()
    res = judge(json.loads(Path(x.change).read_text()))
    Path(x.out).parent.mkdir(parents=True, exist_ok=True)
    Path(x.out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({"verdict": res["verdict"], "decided_by": res["decided_by"], "seconds": res["seconds"]}, default=str))


if __name__ == "__main__":
    pinned.ensure()
    main()
