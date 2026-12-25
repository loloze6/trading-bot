"""Dig 19, before the rule: how many coins list B (places 101 to 160) has each month, and which of the worst coins sat in it.
Counts only: no result of the rule is computed. Why this can't leak: each month's places come from the 90 days before it (opposites_lists.py)."""
import pandas as pd, json
p = pd.read_csv('opposites_lists.csv.gz'); s = pd.read_csv('opposites_lists_spot.csv.gz')
out = {}
for name, d in (('spot', s), ('perp', p)):
    d = d.copy(); d['month'] = d.month.astype(str).str[:7]
    b = d[d.place.between(101, 160)].groupby('month').size(); a = d[d.place <= 60].groupby('month').size()
    out[name] = {'B': b.to_dict(), 'A_under_60': a[a < 60].to_dict()}
    print(name, 'B first month with 15:', b[b >= 15].index.min(), '| B counts', b.iloc[:30].to_dict()); print('  A below 60:', a[a < 60].to_dict())
p['month'] = p.month.astype(str).str[:7]
w = {}
for c, m in (('UNFI', '2022-06'), ('RAVE', '2026-04'), ('HIFI', '2025-09'), ('SIREN', '2026-03'), ('LAB', '2026-05'), ('BABY', '2026-06')):
    q = p[(p.month == m)]; r = q[q.coin.str.startswith(c)]
    n = int(q.place.between(101, 160).sum()); pl = r.place.tolist(); w[f'{c} {m}'] = {'place': pl, 'coins_in_B': n}; print(c, m, pl, 'coins in B', n)
out['worst'] = w; json.dump(out, open('opposites_b.json', 'w'), indent=1)
