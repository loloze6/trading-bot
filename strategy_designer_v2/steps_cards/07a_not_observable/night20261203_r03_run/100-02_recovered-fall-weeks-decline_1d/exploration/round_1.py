def explore(data):
    import numpy as np, pandas as pd
    rows=[]; outc=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            r=b["close"].pct_change()
            sd=r.rolling(30).std()
            z=r/sd
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            loc=(b["close"]-b["low"])/rng
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            fwd=b["close"].shift(-20)/b["close"]-1
            n=len(b)
            rows.append(dict(coin=coin,window=w,bars=n,rc_days=int(rc.sum()),
                fall2_all=int((z<=-2).sum()),fall2_rc=int(((z<=-2)&rc).sum()),
                case_rc=int(((z<=-2)&(loc>=0.5)&rc).sum()),
                fall15_rc=int(((z<=-1.5)&rc).sum()),
                fwd_ok_cases=int(((z<=-2)&(loc>=0.5)&rc&fwd.notna()).sum()),
                forecast_neg=int((b["forecast"]<0).sum())))
            m=(z<=-2)&rc&fwd.notna()
            for i in np.where(m)[0]:
                outc.append(dict(coin=coin,z=z[i],loc=loc[i],fwd=fwd[i]))
    t=pd.DataFrame(rows)
    per_coin=t.groupby("coin")[["bars","rc_days","fall2_all","fall2_rc","case_rc","fall15_rc","fwd_ok_cases","forecast_neg"]].sum()
    per_win=t.groupby("window")[["bars","rc_days","fall2_rc","case_rc"]].sum()
    o=pd.DataFrame(outc)
    tot=per_coin.sum()
    rates=pd.Series({"rc_share":tot.rc_days/tot.bars,
        "fall2_per_rc_day":tot.fall2_rc/max(tot.rc_days,1),
        "case_per_rc_day":tot.case_rc/max(tot.rc_days,1),
        "loc_share_among_fall2_rc":tot.case_rc/max(tot.fall2_rc,1),
        "fall2_per_all_day":tot.fall2_all/tot.bars,
        "cases_per_1000_coin_days":1000*tot.case_rc/tot.bars})
    od=o.describe() if len(o) else "none"
    return {"per_coin":per_coin,"per_window":per_win,"rates":rates,"fall2_rc_outcomes":od,
            "fall2_rc_by_loc_half":o.assign(up=o["loc"]>=0.5).groupby("up")["fwd"].agg(["count","mean","std"]) if len(o) else "none"}
