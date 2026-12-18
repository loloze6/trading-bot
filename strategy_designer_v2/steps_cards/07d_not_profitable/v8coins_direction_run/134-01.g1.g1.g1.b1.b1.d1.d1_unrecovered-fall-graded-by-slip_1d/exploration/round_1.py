def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for c,ws in data["days"].items():
        for w,d in ws.items():
            b=data["bars"][c][w].copy()
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            last=b.groupby("day").last()
            d=d.copy(); d["day"]=pd.to_datetime(d["day"])
            d=d.set_index("day")
            d["trend"]=last["regime_trend"].reindex(d.index)
            d["agit"]=last["regime_agitation"].reindex(d.index)
            d["pos"]=last["postRebalance_current_allocation"].reindex(d.index)
            d["fc"]=last["forecast"].reindex(d.index)
            d["next_book"]=d["book_return"].shift(-1)
            d["next_coin"]=d["coin_return"].shift(-1)
            d["r20"]=d["close"]/d["close"].shift(20)-1
            d["r5"]=d["close"]/d["close"].shift(5)-1
            d["vol20"]=d["coin_return"].rolling(20).std()
            d["coin"]=c; d["win"]=w
            d["wnum"]=int(w[1:])
            rows.append(d.reset_index())
    D=pd.concat(rows)
    D["inreg"]=(D.trend=="falling")&(D.agit=="calm")
    R=D[D.inreg & D.next_book.notna()]
    bk=R.groupby(["wnum","day"]).next_book.mean().sort_index()
    eq=(1+bk).cumprod(); dd=eq/eq.cummax()-1
    out={}
    out["chain"]=pd.Series({"days":len(bk),"mean":bk.mean(),"std":bk.std(),"maxdd":dd.min(),"final":eq.iloc[-1]})
    # drawdown episodes
    dfb=pd.DataFrame({"r":bk.values,"dd":dd.values,"w":[i[0] for i in bk.index]})
    out["dd_by_window"]=dfb.groupby("w").agg(n=("r","size"),sum=("r","sum"),mindd=("dd","min"))
    # contributions by coin/window
    Rp=R[R.pos.abs()>1e-9]
    out["by_coin"]=Rp.groupby("coin").agg(n=("next_book","size"),sum=("next_book","sum"),mean=("next_book","mean"))
    # trades
    tr=[]
    for c,ws in data["trades"].items():
        for w,t in ws.items():
            t=t.copy(); t["coin"]=c; t["w"]=w; tr.append(t)
    T=pd.concat(tr)
    T["dur_d"]=T.duration_minutes/1440
    out["trades"]=T.groupby("coin").agg(n=("net_profit_loss_percent","size"),mean=("net_profit_loss_percent","mean"),sum=("net_profit_loss_percent","sum"),mn=("net_profit_loss_percent","min"),dur=("dur_d","mean"))
    out["trade_dist"]=T.net_profit_loss_percent.describe()
    # worst 10 trades features
    T["absfc"]=T.entry_forecast.abs()
    out["worst"]=T.sort_values("net_profit_loss_percent")[["coin","w","net_profit_loss_percent","dur_d","entry_forecast"]].head(12).reset_index(drop=True)
    out["fc_vs_pl"]=pd.Series({"spearman":stats.spearmanr(T.absfc,T.net_profit_loss_percent).correlation,"n":len(T)})
    # position days: next coin return by position, also days held outside regime
    P=D[D.pos.abs()>1e-9]
    out["pos_days_regime"]=P.groupby(["inreg"]).agg(n=("next_book","size"),sum=("next_book","sum"))
    return out
