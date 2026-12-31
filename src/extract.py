"""Extract only the fields used in the analysis from the original Parquet files."""
from pathlib import Path
import pandas as pd
p=Path(__file__).resolve().parents[1]; raw=p/'data/raw'; work=p/'data/work'; work.mkdir(exist_ok=True)
for file,cols,out in [('train-00000-of-00001.parquet',['task_id','tool_id','mcp_id','match_quality','cosine_similarity'],'17_matches.csv.gz'),('ate_tasks.parquet',['task_id','task_text','soc_code','software_performable','sfi_score'],'17_tasks.csv.gz')]:
    d=pd.read_parquet(raw/file,columns=cols,engine='pyarrow')
    if 'software_performable' in d: d['software_performable']=d['software_performable'].astype(int)
    d.to_csv(work/out,index=False)
    print(file,len(d))
