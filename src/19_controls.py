from pathlib import Path
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
from scipy.stats import spearmanr
p=Path(__file__).resolve().parents[1]/'data/work'
d=pd.read_csv(p/'18_integrated.csv').dropna(subset=['worker_mean','expert_mean','soc_code','sfi_score','software_performable']).copy()
print('N',len(d),'occupations',d.soc_code.nunique(),'good coverage',sum(d.good_tools>0))
for col in ['worker_mean','expert_mean','sfi_score']:
 d[col+'_z']=(d[col]-d[col].mean())/d[col].std()
for outcome in ['good_tools','good_servers','good_partial_tools']:
 d['y']=np.log1p(d[outcome]); d['present']=(d[outcome]>0).astype(int)
 for y in ['y','present']:
  for controls in ['', ' + sfi_score_z + software_performable + C(soc_code)']:
   m=smf.ols(y+' ~ worker_mean_z + expert_mean_z'+controls,d).fit(cov_type='cluster',cov_kwds={'groups':d.soc_code})
   print(outcome,y,'adjusted' if controls else 'unadjusted','R2',round(m.rsquared,3))
   for v in ['worker_mean_z','expert_mean_z']:
    print(v,round(m.params[v],4),m.conf_int().loc[v].round(4).tolist(), 'p',format(m.pvalues[v],'.5g'))
   diff=m.t_test('expert_mean_z = worker_mean_z'); print('difference',float(np.asarray(diff.effect).item()),'p',float(diff.pvalue))
