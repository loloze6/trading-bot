"""1h candles, to 2021-12 only, of every other USDT pair Binance spot listed before mid-2021, the dead ones included; not our 20, not the 4 final
coins, not stable or national currencies nor leveraged tokens. Four probe months say which pairs exist. -> /root/d/1h_others"""
import sys, os; sys.argv = ["", "1h"]; src = open("fetch.py").read().split("os.makedirs")[0].replace('/root/d/{bar}/', '/root/d/1h_others/'); exec(src); os.makedirs("/root/d/1h_others", exist_ok=True)
bad = set("ICP CVX QNT MANA USDC BUSD TUSD PAX USDP USDS USDSB SUSD DAI UST EUR GBP AUD BRL TRY RUB NGN UAH IDRT BIDR BKRW BVND PAXG WBTC BCC BCHABC BCH FDUSD AEUR VAI".split()) | set(COINS)
pairs = [p for p in open("/root/d/pairs.txt").read().split() if p[:-4] not in bad and not p[:-4].endswith(("UP", "DOWN", "BULL", "BEAR"))]
with ThreadPoolExecutor(24) as ex:
    pr = [(p, m) for p in pairs for m in ("2018-07", "2019-06", "2020-03", "2021-01")]; r = list(ex.map(one, pr)); have = sorted({p for (p, m), k in zip(pr, r) if k == 1})
    print(len(have), "pairs", flush=True); jobs = [(p, m) for p in have for m in MONTHS]; r = list(ex.map(one, jobs)); print({k: r.count(k) for k in set(r)})
