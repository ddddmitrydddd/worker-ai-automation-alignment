from pathlib import Path
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
p=Path(__file__).resolve().parents[1]/'data/work'
d=pd.read_csv(p/'18_integrated.csv').dropna(subset=['worker_mean','expert_mean','soc_code','sfi_score','software_performable']).copy()
for c in ['worker_mean','expert_mean','sfi_score']:
 d[c+'_z']=(d[c]-d[c].mean())/d[c].std()
d['y']=np.log1p(d.good_tools)
formula='y ~ worker_mean_z + expert_mean_z + sfi_score_z + software_performable + C(soc_code)'
for label,s in [('all',d),('2+ ratings',d[(d.worker_count>=2)&(d.expert_count>=2)]),('3+ ratings',d[(d.worker_count>=3)&(d.expert_count>=3)]),('exclude top 1% supply',d[d.good_tools<=d.good_tools.quantile(.99)]),('software only',d[d.software_performable==1])]:
 m=smf.ols(formula.replace(' + software_performable','') if s.software_performable.nunique()==1 else formula,s).fit(cov_type='cluster',cov_kwds={'groups':s.soc_code}); print(label,len(s), 'occupations',s.soc_code.nunique()); print(m.params[['worker_mean_z','expert_mean_z']].to_string()); print(m.conf_int().loc[['worker_mean_z','expert_mean_z']].to_string()); print('difference p',float(m.t_test('expert_mean_z = worker_mean_z').pvalue))
