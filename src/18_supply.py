from pathlib import Path
import pandas as pd, numpy as np
from scipy.stats import spearmanr, mannwhitneyu
p=Path(__file__).resolve().parents[1]/'data/work'; root=p.parent/'raw'
w=pd.read_csv(root/'domain_worker_desires.csv'); e=pd.read_csv(root/'expert_ratings_expert_rated_technological_capability.txt').drop_duplicates()
a=pd.read_csv(p/'17_matches.csv.gz'); t=pd.read_csv(p/'17_tasks.csv.gz'); assert t.task_id.is_unique
j=w.groupby('Task ID')['Automation Desire Rating'].agg(worker_mean='mean',worker_count='size').join(e.groupby('Task ID')['Automation Capacity Rating'].agg(expert_mean='mean',expert_count='size')).dropna().join(t.set_index('task_id'),how='left')
print('WORKBank overlap',len(j),j.task_text.notna().sum()); print('ATE orphan match IDs',(~a.task_id.isin(t.task_id)).sum())
wt=w.groupby('Task ID').Task.first(); print('Exact task text matches',sum(j.task_text==wt.reindex(j.index)))
j=j[j.task_text.notna()].copy()
for label,subset in [('good',a[a.match_quality=='good']),('good_partial',a[a.match_quality.isin(['good','partial'])])]:
 j[label+'_tools']=subset.groupby('task_id').tool_id.nunique().reindex(j.index,fill_value=0); j[label+'_servers']=subset.groupby('task_id').mcp_id.nunique().reindex(j.index,fill_value=0)
for name,s in [('all',j),('2+ ratings',j[(j.worker_count>=2)&(j.expert_count>=2)]),('software only',j[j.software_performable==1])]:
 print('\n',name,len(s))
 for c in ['good_tools','good_servers','good_partial_tools']:
  print(c,'coverage',sum(s[c]>0),'median',s[c].median(),'max',s[c].max())
  for v in ['worker_mean','expert_mean']:
   r=spearmanr(s[c],s[v]); print(v,'rho',round(r.statistic,4),'p',format(r.pvalue,'.5g'),'means present/absent',round(s.loc[s[c]>0,v].mean(),3),round(s.loc[s[c]==0,v].mean(),3))
j.to_csv(p/'18_integrated.csv')
