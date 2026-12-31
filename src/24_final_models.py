"""Machine-readable focal estimates; occupation-clustered normal-reference CIs."""
from pathlib import Path
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
p=Path(__file__).resolve().parents[1]
d=pd.read_csv(p/'data/work/18_integrated.csv').dropna(subset=['worker_mean','expert_mean','soc_code','sfi_score','software_performable']).copy()
for c in ['worker_mean','expert_mean','sfi_score']: d[c+'_z']=(d[c]-d[c].mean())/d[c].std()
rows=[]
for definition in ['good_tools','good_servers','good_partial_tools']:
    for outcome in ['log_count','presence']:
        d['y']=np.log1p(d[definition]) if outcome=='log_count' else (d[definition]>0).astype(int)
        m=smf.ols('y ~ worker_mean_z + expert_mean_z + sfi_score_z + software_performable + C(soc_code)',d).fit(cov_type='cluster',cov_kwds={'groups':d.soc_code})
        assert np.linalg.matrix_rank(m.model.exog)==m.model.exog.shape[1]
        for label,contrast in [('worker','worker_mean_z=0'),('expert','expert_mean_z=0'),('expert_minus_worker','expert_mean_z=worker_mean_z')]:
            c=m.t_test(contrast); lo,hi=c.conf_int()[0]
            rows.append(dict(definition=definition,outcome=outcome,term=label,n=len(d),occupations=d.soc_code.nunique(),estimate=float(np.asarray(c.effect).item()),ci_low=lo,ci_high=hi,p_value=float(c.pvalue),r_squared=m.rsquared))
out=pd.DataFrame(rows)
out.to_csv(p/'results/focal_models.csv',index=False)
print(out.to_string(index=False))
