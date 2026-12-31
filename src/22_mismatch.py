from pathlib import Path
import pandas as pd
from scipy.stats import fisher_exact
from statsmodels.stats.proportion import proportion_confint
p=Path(__file__).resolve().parents[1]/'data/work'
d=pd.read_csv(p/'18_integrated.csv'); d=d[(d.worker_count>=2)&(d.expert_count>=2)].copy()
for label,lo,hi in [('absolute',2.5,3.5),('midpoint',3,3),('quartiles',None,None)]:
 if lo is None:
  wl,wh=d.worker_mean.quantile([.25,.75]); el,eh=d.expert_mean.quantile([.25,.75])
 else: wl=el=lo; wh=eh=hi
 print(label,'N',len(d),'thresholds',wl,wh,el,eh)
 groups={'high desire / high capability':(d.worker_mean>wh)&(d.expert_mean>eh),'low desire / high capability':(d.worker_mean<wl)&(d.expert_mean>eh),'high desire / low capability':(d.worker_mean>wh)&(d.expert_mean<el),'low desire / low capability':(d.worker_mean<wl)&(d.expert_mean<el)}
 for name,mask in groups.items():
  s=d[mask]; n=len(s); k=int((s.good_tools>0).sum()); ci=proportion_confint(k,n,method='wilson'); print(name,n,k,round(k/n,3),tuple(round(x,3) for x in ci),'mean tools',round(s.good_tools.mean(),2))
 a=d[groups['high desire / high capability']]; b=d[groups['low desire / high capability']]; print('high capability coverage comparison Fisher',fisher_exact([[sum(a.good_tools>0),sum(a.good_tools==0)],[sum(b.good_tools>0),sum(b.good_tools==0)]]))

print("Inclusive absolute thresholds (>=3.5, <=2.5):",int(((d.worker_mean>=3.5)&(d.expert_mean<=2.5)).sum()),int(((d.worker_mean<=2.5)&(d.expert_mean>=3.5)).sum()))
