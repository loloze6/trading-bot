"""Work 19: which of the common records counted complete hold a coin-window today's rule refuses, and does an answer depend on it?   VENV_PYTHON -W ignore whole/too_many.py   -> whole/too_many.csv (a line a record), whole/too_many_windows.csv (a line a window)
Records: pull/tables/stale.csv less jobs.csv. Too many = in the record's chart file, refused by common_record.coin_windows today (the plan's own warm-up, spot price files).
Answers: the chart file is unpacked in a temporary folder outside the repository (one bars file a coin-window, the trades, run.md), then step 5's and step 6's OWN helpers run on it, unchanged (the plan's measure.py: no model call), once with every window (PROOF: must give the record's own figures) and once without the windows too many.
Coins read: common_record_coins(), named; a final coin among them stops the script. Why this can't leak: finished records read again; a window is left out by dates and files, never by its gain; nothing after 2026-08-31.
Two measures read a column the chart file does not keep. It is put back (`column`), and believed only if the record's own t comes back: 001-01: the detector's "trending" = the close above that of 60 days before (daily price file, closes to that day); 010-03: the RSI's side, taken as the forecast's, so its situation check is passed by construction and NOT checked again."""
import gzip, json, os, re, shutil, subprocess, sys, tempfile; from pathlib import Path
import pandas as pd
import remake as R
cr, bt, S, H, COINS = R.cr, R.bt, R.S, R.H, R.COINS; SYM = [c + "USD" for c in COINS]; TMP = Path(tempfile.mkdtemp(prefix="too_many_")); _w = {}
def column(rid, c, g):
    if rid.startswith("001-01_"):
        q = pd.read_csv(cr.coins.DATA / f"kraken_{c}_1d.csv"); q = pd.Series(q["close"].to_numpy(), index=q.iloc[:, 0].astype(str).str[:10]); up = (q / q.shift(60) - 1 > 0); return g.assign(regime=["trending" if up.get(str(t)[:10], False) else "other" for t in g.timestamp], **{"debug_info.components.rsi_mom.last_history_value": -1.0})
    return g.assign(**{"debug_info.components.rsi_side.last_history_value": -g.forecast}) if rid.startswith("010-03_") else g
def rule(plan, bar):
    s = cr.coins.plan_warmup(sys.executable, plan.with_name(plan.stem + "_config.json"), bar)
    if (s, bar) not in _w: _w[s, bar] = cr.coin_windows(R.W, COINS, cr.coins.usable, s, None, bar)
    return _w[s, bar]
def again(old, plan, measure, run, rid, drop, tag):
    root = TMP / R.name(f"{run}__{rid}") / tag; rec = root / rid; rec.mkdir(parents=True); t = (old / "run.md").read_text(); (rec / "run.md").write_text(re.sub(r"^- Plan: `.*?`", f"- Plan: `{plan}`", t, count=1, flags=re.M)); shutil.copy(old / "config.json", rec) if (old / "config.json").exists() else None
    b = pd.read_csv(old / "chart_bars.csv.gz"); x = pd.read_csv(old / "chart_trades.csv.gz"); assert set(b.coin) <= set(SYM); x = {k: g for k, g in x.groupby(["coin", "window"])}
    for (c, w), g in b.groupby(["coin", "window"], sort=False):
        if (c[:-3], int(w[1:])) in drop: continue
        d = rec / c / w; d.mkdir(parents=True); column(rid, c, g).drop(columns=["coin", "window"]).rename(columns={"value": "postRebalance_total_value", "position": "postRebalance_current_allocation"}).to_csv(d / "bars.csv.gz", index=False, compression={"method": "gzip", "compresslevel": 1})
        with gzip.open(d / "trades.json.gz", "wt") as fh: fh.write(x[c, w].drop(columns=["coin", "window"]).to_json(orient="records") if (c, w) in x else "[]")
    log = ""
    for cmd in ([S / "05_verification/helper/make_verdict.py", plan, "--python", sys.executable, "--records-root", root, "--verdicts-dir", root / "v", "--measure", measure], [S / "06_profitability/helper/check_profitability.py", rec, "--checks-dir", root / "c"]):
        q = subprocess.run([sys.executable, *map(str, cmd)], capture_output=True, text=True); log += (q.stdout + q.stderr)[-200:]
    L = lambda p: json.loads(p.read_text()) if p.exists() else {}; v, c = L(root / "v" / rid / "result.json"), L(root / "c" / rid / "result.json"); st = (v.get("main_measure") or {}).get("statistic")
    o = R.answers({"step5": {"status": v.get("status"), "statistic": st.get("value") if isinstance(st, dict) else None}, "step6": {"status": c.get("status"), "measures": c.get("measures", [])}}); shutil.rmtree(root); return o, log
if __name__ == "__main__":
    st = pd.read_csv(H.parent / "pull/tables/stale.csv"); J = set(pd.read_csv(H / "jobs.csv").key); keys = sorted(set(st.key) - J); v8 = {b["key"] for b in json.loads((S / "orchestration/combine/portfolios/v8/portfolio.json").read_text())["books"]}; print(len(keys), "records;", len(v8 & set(keys)), "of v8's", len(v8)); A, Wd = [], []; only = sys.argv[1:]
    for k in keys:
        if only and R.name(k) not in only: continue
        run, rid = k.split("__", 1); f = cr.folders(run, S); old = f["backtests"] / rid; plan, measure, _ = cr.find_plan(run, rid); plan, measure = plan.resolve(), measure.resolve(); bar = cr.header_fields(plan.read_text())["data-bar"]; z = rule(plan, bar); rec = json.loads((f["result"] / f"{rid}.json").read_text()); d = bt.book_days(old, COINS); d["w"] = d.window.str[1:].astype(int); d["c"] = d.coin.str[:-3]
        h = pd.read_csv(old / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp"]); assert str(h.timestamp.max())[:10] <= "2026-08-31"; h = h[["coin", "window"]].drop_duplicates(); have = {(c[:-3], int(w[1:])) for c, w in zip(h.coin, h.window)}; bad = have - {(c, i) for c in COINS for i in z[c][0]}; tot = d.ret.sum()
        r = {"name": R.name(k), "key": k, "bar": bar, "v8": k in v8, "made": str(rec.get("made_utc"))[:10], "windows": len(have), "too many": len(bad), "which": " ".join(f"{c}/w{i}" for c, i in sorted(bad))}; share = held = 0
        for c, i in sorted(bad):
            g = d[(d.c == c) & (d.w == i)]; n = int((g.prev_pos.abs() > 1e-9).sum()); share += g.ret.sum(); held += n; Wd.append({"name": r["name"], "v8": r["v8"], "coin": c, "window": i, "from": str(g.day.min())[:10], "to": str(g.day.max())[:10], "why refused": next((str(q) for q, l in z[c][1].items() if i in l), "?"), "days": len(g), "days held": n, "gain, sum of days": round(g.ret.sum(), 5), "share of the record's": round(g.ret.sum() / tot, 5)})
        r.update({"days held there": held, "gain there": round(share, 5), "record's gain": round(tot, 4), "share": round(share / tot, 5)}); a = R.answers(rec)
        if bad:
            (al, l1), (wo, l2) = again(old, plan, measure, run, rid, set(), "all"), again(old, plan, measure, run, rid, bad, "less"); near = lambda p, q: (p is None and q is None) or (p is not None and q is not None and abs(p - q) <= 2e-3 * max(1, abs(p)))
            r.update({"proof step5": a[0] == al[0] and near(a[1], al[1]), "proof step6": a[2] == al[2] and all(near(p, q) for p, q in zip(a[3:], al[3:]))})
            for n, i in (("step5", 0), ("t", 1), ("step6", 2), ("sharpe", 3), ("less holding", 4), ("calmar", 5)): r[n + " record"], r[n + " all"], r[n + " without"] = a[i], al[i], wo[i]
            if not (r["proof step5"] and r["proof step6"]): print("  proof fails", r["name"], a, al, l1[-300:].replace("\n", " | "))
            print(r["name"], bar, "v8" if r["v8"] else "", r["made"], r["which"], "| held", held, "share", r["share"], "|", al[0], "->", wo[0], al[1], wo[1], "|", al[2], "->", wo[2], al[3], wo[3], al[5], wo[5], flush=True)
        A.append(r)
    shutil.rmtree(TMP); A = pd.DataFrame(A)
    if not only: A.to_csv(H / "too_many.csv", index=False); pd.DataFrame(Wd).to_csv(H / "too_many_windows.csv", index=False)
    print(len(A), "records;", int((A["too many"] > 0).sum()), "hold a window too many;", int(A["too many"].sum()), "windows")
