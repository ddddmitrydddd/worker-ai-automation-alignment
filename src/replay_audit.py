"""Local audit: rerun both extraction paths and compare analytical outputs.
Usage: python src/replay_audit.py /path/to/legacy_csv_directory
Requires the two retained CSV.gz files and hash-verified data/raw inputs.
Uses temporary directories and deletes generated row-level files at completion.
"""
from pathlib import Path
import shutil, subprocess, tempfile, sys, os
import pandas as pd
root=Path(__file__).resolve().parents[1]
legacy=Path(sys.argv[1]).resolve()
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
def invoke(r,script):
    subprocess.run([sys.executable,str(r/'src'/script)],check=True,env=env)
with tempfile.TemporaryDirectory(prefix='project4-replay-') as tmp:
    locations={}
    for method in ['legacy','pyarrow']:
        r=Path(tmp)/method; r.mkdir()
        shutil.copytree(root/'src',r/'src')
        (r/'data/work').mkdir(parents=True)
        shutil.copy2(root/'data/sources.json',r/'data/sources.json')
        (r/'data/raw').symlink_to(root/'data/raw',target_is_directory=True)
        invoke(r,'acquire.py')
        if method=='legacy':
            for name in ['17_matches.csv.gz','17_tasks.csv.gz']: shutil.copy2(legacy/name,r/'data/work'/name)
            invoke(r,'verify_extraction.py')
        else: invoke(r,'extract.py')
        invoke(r,'run.py')
        locations[method]=r
    l,r=locations.values()
    a,b=[pd.read_csv(x/'data/work/18_integrated.csv') for x in [l,r]]
    pd.testing.assert_frame_equal(a,b,check_dtype=False,rtol=1e-12,atol=1e-12)
    print('Integrated frame agreement',a.shape)
    for f in sorted((l/'results').glob('*')):
        if f.name=='figures.txt': continue
        assert f.read_bytes()==(r/'results'/f.name).read_bytes(),f.name
        print('Identical:',f.name)
    for f in sorted((l/'figures').glob('*.png')):
        assert f.read_bytes()==(r/'figures'/f.name).read_bytes(),f.name
        print('Identical:',f.name)
