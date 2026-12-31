"""Structural validation and deterministic text-screen sample (no row data saved).
The 35 labels are the finalization bot's recorded judgments, not human ground truth.
Run locally with authorized source data. --show prints sample text locally only.
"""
from pathlib import Path
import sys
import pandas as pd
p=Path(__file__).resolve().parents[1]/'data/raw'
a=pd.read_parquet(p/'train-00000-of-00001.parquet',columns=['task_id','tool_id','mcp_id','rank','task_text','soc_code','tool_name','tool_description','match_quality','cosine_similarity'])
t=pd.read_parquet(p/'ate_tasks.parquet')
w=pd.read_csv(p/'domain_worker_desires.csv')
e=pd.read_csv(p/'expert_ratings_expert_rated_technological_capability.txt')
print('Worker rows and raters:',len(w),w['User ID'].nunique())
print('Expert rows and raters:',len(e),e['User ID'].nunique(),'after exact dedup:',len(e.drop_duplicates()))
assert t.task_id.is_unique and a.tool_id.is_unique
print('Unique tools and represented servers:',a.tool_id.nunique(),a.mcp_id.nunique())
print('Ranks:',a['rank'].value_counts().to_dict())
print('Quality:',a.match_quality.value_counts(dropna=False).to_dict())
print('Orphan IDs:',(~a.task_id.isin(t.task_id)).sum())
b=t.set_index('task_id')
m=~a.task_text.eq(a.task_id.map(b.task_text))
overlap=a.task_id.isin(w['Task ID'].astype(str))
print('Text discrepancies:',m.sum(),'distinct tasks:',a.loc[m,'task_id'].nunique(),'in WORKBank:',(m&overlap).sum())
print('SOC discrepancies:',(~a.soc_code.eq(a.task_id.map(b.soc_code))).sum())
s=a[overlap].copy()
print('WORKBank matches by quality:',s.match_quality.value_counts(dropna=False).to_dict())
print('Good matches without descriptions:',s[s.match_quality=='good'].tool_description.isna().sum())
sample=pd.concat([g.sample(n={'good':20,'partial':10,'bad':5}[k],random_state=20261229) for k,g in s.groupby('match_quality')]).sample(frac=1,random_state=20261230).reset_index(drop=True)
# A stricter text-only screen: F = plausible full action; P = component/ambiguous; U = unrelated or no clear relation.
labels='P U P P F U U U U P F P U U P F F F U P F U F F P P F P U U U U U P P'.split()
if '--show' in sys.argv:
    for i,r in sample.iterrows(): print(i+1,'TASK:',r.task_text,'| TOOL:',r.tool_name,'| DESC:',str(r.tool_description)[:500])
else:
    print('Distinct task IDs per stratum:',sample.groupby('match_quality').task_id.nunique().to_dict())
    print(pd.crosstab(sample.match_quality,labels,rownames=['ATE'],colnames=['bot screen']))
