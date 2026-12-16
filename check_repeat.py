import json
import os
from pathlib import Path
max_diff=0.; leaves=0

def compare(a,b):
    global max_diff,leaves
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif type(a) is float:
        leaves+=1;diff=abs(a-b);max_diff=max(max_diff,diff);assert diff<=1e-10
    else:assert a==b
compare(json.loads(Path('results/cases.json').read_text()),json.loads(Path('repeat/cases.json').read_text()))
report={'execution_context':'GitHub Actions' if os.environ.get('GITHUB_ACTIONS') else 'local','passed':True,'float_leaves':leaves,'max_abs_diff':max_diff,'tolerance':1e-10,'other_values':'exact'}
Path('CLOUD_REPRODUCTION.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
