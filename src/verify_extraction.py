"""Compare retained legacy CSVs directly to conventional Parquet decoding.
Run with legacy CSVs present in data/work, BEFORE standard extraction.
No source rows or identifiers are printed.
"""
from pathlib import Path
import pandas as pd
import numpy as np
p=Path(__file__).resolve().parents[1]/'data'
for source,derived,strings,numeric in [
 ('train-00000-of-00001.parquet','17_matches.csv.gz',['task_id','tool_id','mcp_id','match_quality'],['cosine_similarity']),
 ('ate_tasks.parquet','17_tasks.csv.gz',['task_id','task_text','soc_code'],['sfi_score'])]:
    a=pd.read_csv(p/'work'/derived,dtype={c:'string' for c in strings},keep_default_na=False,na_values=[''],float_precision='round_trip')
    b=pd.read_parquet(p/'raw'/source,columns=list(a.columns),engine='pyarrow')
    assert len(a)==len(b)
    for c in strings:
        pd.testing.assert_series_equal(a[c],b[c].astype('string'),check_names=False)
    for c in numeric:
        np.testing.assert_allclose(a[c],b[c],rtol=1e-12,atol=1e-12,equal_nan=True)
        print(c,'max absolute difference',np.nanmax(np.abs(a[c]-b[c])))
    if 'software_performable' in a:
        np.testing.assert_array_equal(a['software_performable'].astype(int),b['software_performable'].astype(int))
    print(source,'row-wise agreement',len(a),'rows,',len(a.columns),'columns')
