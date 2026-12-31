from pathlib import Path
import pandas as pd
from scipy.stats import spearmanr
p=Path(__file__).resolve().parents[1]/'data/work'
a=pd.read_csv(p/'17_matches.csv.gz'); j=pd.read_csv(p/'18_integrated.csv').set_index('Task ID')
print('N',len(j)); print(a.groupby('match_quality').cosine_similarity.quantile([.1,.5,.9]).unstack())
for quality in ['good','good+partial','all']:
 b=a if quality=='all' else a[a.match_quality.isin(quality.split('+'))]
 for threshold in [0,.5,.6,.7,.8]:
  c=b[b.cosine_similarity>=threshold].groupby('task_id').tool_id.nunique().reindex(j.index,fill_value=0)
  print(quality,threshold,'covered',sum(c>0),'desire',round(spearmanr(c,j.worker_mean).statistic,3),'capability',round(spearmanr(c,j.expert_mean).statistic,3))
