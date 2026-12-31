"""Verify local input bytes or download originals from the attributed repositories.
A candidate historical revision is tried first; SHA-256, not a URL, defines the data version.
"""
from pathlib import Path
import json, hashlib, urllib.request
p=Path(__file__).resolve().parents[1]/'data'; raw=p/'raw'; raw.mkdir(exist_ok=True)
def digest(f):
    with f.open('rb') as stream: return hashlib.file_digest(stream,'sha256').hexdigest()
for name,info in json.loads((p/'sources.json').read_text()).items():
    f=raw/name
    if not f.exists():
        errors=[]; tmp=f.with_suffix(f.suffix+'.download')
        for url in [info['candidate_revision_url'],info['url']]:
            try:
                urllib.request.urlretrieve(url,tmp)
                if digest(tmp)!=info['sha256']: raise ValueError('hash mismatch')
                tmp.replace(f); break
            except Exception as err:
                errors.append(f'{url}: {err}'); tmp.unlink(missing_ok=True)
        if not f.exists(): raise RuntimeError(f'Could not retrieve verified {name}; supply the historical copy. '+str(errors))
    if digest(f)!=info['sha256']: raise ValueError(f'Source changed: {name}; obtain matching historical copy before proceeding')
    print(name,'verified')
