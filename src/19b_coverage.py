from pathlib import Path
import pandas as pd, numpy as np
from scipy.stats import spearmanr
p=Path(__file__).resolve().parents[1]/'data/work'
d=pd.read_csv(p/'18_integrated.csv')
# Decompose supply into coverage and abundance conditional on coverage.
for outcome in ['good_tools','good_servers','good_partial_tools']:
 s=d[d[outcome]>0]; print(outcome,'covered',len(s),'of',len(d),'median positive',s[outcome].median(),'max',s[outcome].max())
 for x in ['worker_mean','expert_mean']:
  print(x,'covered mean',s[x].mean(),'uncovered mean',d.loc[d[outcome]==0,x].mean(),'conditional rho',spearmanr(s[x],s[outcome]).statistic)
# Occupation block bootstrap for conditional correlations and their difference.
rng=np.random.default_rng(20261229)
s=d[d.good_tools>0].copy(); groups=[g[['worker_mean','expert_mean','good_tools']].to_numpy() for _,g in s.groupby('soc_code')]; print('covered occupations',len(groups))
vals=[]
for _ in range(2000):
 a=np.concatenate([groups[i] for i in rng.integers(len(groups),size=len(groups))]); r=spearmanr(a).statistic; vals.append([r[0,2],r[1,2],r[1,2]-r[0,2]])
print('bootstrap 95% intervals (worker, expert, difference):',np.quantile(vals,[.025,.975],axis=0))
