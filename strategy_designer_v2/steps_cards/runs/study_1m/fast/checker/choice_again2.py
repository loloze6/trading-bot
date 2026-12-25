"""After choice_again.py (choose, near): weights with twins counted as one, where the tie-break gain comes from, how many separate sources each set holds. Written after the choices were seen: described, no verdict hangs on it.
  same environment, VENV_PYTHON -W ignore choice_again2.py    -> printed, kept in choice_again2.txt     Why this cannot leak: finished records to 2026-08-31, nothing chosen."""
import sys; sys.argv=["x","x"]; sys.path.insert(0,'.')
import choice_again as A, pandas as pd, numpy as np, json
X=A.load("committed"); Y=A.load("whole"); r=pd.read_pickle(A.C/"choose.pkl"); fa=A.canon(X); w=pd.read_csv(A.os.environ["WHO"]); z=w[(w.records=="whole")&w.chosen]; TH=dict(zip(z.book,z.weight)); near=pd.read_pickle(A.C/"nearest.pkl"); fw=A.canon(Y)
W0=A.weights(X,r["committed"]["held"]); a={fa[k]:v for k,v in W0.items()}; b={fa[k]:v for k,v in A.V28.items()}; print("weights committed against v28, twins as one: largest gap",max(abs(a[k]-b[k]) for k in b))
W1=A.weights(Y,r["whole"]["held"]); a={fw[k]:v for k,v in W1.items()}; b={fw[k]:v for k,v in TH.items()}; print("weights whole against theirs: largest gap",max(abs(a.get(k,0)-b.get(k,0)) for k in set(a)|set(b)))
i,C,cmp=A.mat(r["whole"])
for n,H in (("mine",r["whole"]["held"]),("nearest",near)):
    ix=[i[k] for k in H]; q=[C[p,s] for t,p in enumerate(ix) for s in ix[t+1:] if cmp[p,s]]; print(n,"pairs compared",len(q),"mean link",round(np.mean(q),3),"by bar",pd.Series([A.ROWS[k]["bar"] for k in H]).value_counts().to_dict())
print("nearest drops of v28:",[(A.nm(k),A.ROWS[k]["bar"]) for k in A.V28 if k not in near],"adds",[A.nm(k) for k in near if k not in A.V28])
# independent bets held: how many separate sources, on whole records (participation of the daily returns' links)
for n,H in (("v28",list(A.V28)),("mine",r["whole"]["held"]),("nearest",near)):
    Q=pd.DataFrame({k:Y[k][3] for k in H}).fillna(0)[np.isin(A.WIN,range(1,33))]; e=np.linalg.eigvalsh(Q.corr()); print(n,"separate sources (1/sum of squared shares)",round(float(e.sum()**2/(e**2).sum()),1), "book's swing at its weights", round(1e4*float((Q@np.array([ {**A.V28,**W1,**A.weights(Y,near)}[k] for k in H])).std()),2))
five={k:v for k,v in A.step5_now().items() if k in A.CAND and v[0]!=v[1] and v[1]=="confirmed"}; h=set(r["whole, step 5 of the remade records"]["held"]); print("step 5 now confirmed:",[(A.nm(k),k in h) for k in five]); g=lambda H:{fw[k] for k in H}; print("with those verdicts: size 33, shared with theirs",len(g(h)&g(TH)),"v28 members out",len(g(A.V28)-g(h)))
