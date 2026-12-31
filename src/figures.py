from pathlib import Path
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.stats import spearmanr
import statsmodels.formula.api as smf
p=Path(__file__).resolve().parents[1]; d=pd.read_csv(p/'data/work/18_integrated.csv'); a=pd.read_csv(p/'data/work/17_matches.csv.gz'); out=p/'figures'; out.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'figure.dpi':150,'axes.spines.top':False,'axes.spines.right':False})
def save(name): plt.tight_layout(); plt.savefig(out/(name+'.png'),dpi=180); plt.close()
fig,ax=plt.subplots(figsize=(6,3)); vals=[spearmanr(d.good_tools,d[x]).statistic for x in ['worker_mean','expert_mean']]; ax.barh(['Worker desire','Expert capability'],vals); ax.axvline(0,color='black',lw=.8); ax.set_xlim(-.05,.22); ax.set_xlabel('Spearman correlation (844 tasks)'); save('01_correlations')
z=d.dropna(subset=['worker_mean','expert_mean','soc_code','sfi_score','software_performable']).copy(); z['y']=np.log1p(z.good_tools)
for x in ['worker_mean','expert_mean','sfi_score']: z[x+'_z']=(z[x]-z[x].mean())/z[x].std()
m=smf.ols('y ~ worker_mean_z + expert_mean_z + sfi_score_z + software_performable + C(soc_code)',z).fit(cov_type='cluster',cov_kwds={'groups':z.soc_code}); keys=['worker_mean_z','expert_mean_z']; v=m.params[keys]; ci=m.conf_int().loc[keys]; fig,ax=plt.subplots(figsize=(6,3)); ax.errorbar(v,[0,1],xerr=[v-ci[0],ci[1]-v],fmt='o',capsize=4); ax.set_yticks([0,1],['Worker desire','Expert capability']); ax.axvline(0,color='black',lw=.8); ax.set_xlabel('Log-count coefficient per SD (95% CI)'); save('02_adjusted')
fig,ax=plt.subplots(figsize=(6,3)); ax.bar(['Good','Good or partial'],[(d.good_tools>0).mean()*100,(d.good_partial_tools>0).mean()*100]); ax.set_ylim(0,100); ax.set_ylabel('Tasks with recorded match (%)'); save('03_coverage')
fig,ax=plt.subplots(figsize=(6,3)); thresholds=[0,.5,.6,.7]; g=a[a.match_quality=='good']; j=d.set_index('Task ID');
for x,label in [('worker_mean','Worker desire'),('expert_mean','Expert capability')]:
 vals=[spearmanr(g[g.cosine_similarity>=t].groupby('task_id').tool_id.nunique().reindex(j.index,fill_value=0),j[x]).statistic for t in thresholds]; ax.plot(range(4),vals,marker='o',label=label)
ax.set_xticks(range(4),['None','0.50','0.60','0.70']); ax.set_xlabel('Minimum similarity'); ax.set_ylabel('Spearman correlation'); ax.legend(); save('04_sensitivity')
