import json
import os
from pathlib import Path
max_diff=0.; leaves=0; excluded=0

def compare(a,b,path=()):
    global max_diff,leaves,excluded
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:
            if path and path[-1]=='wrong' and k in ['rotation','translation','actual_error','rotation_error']:
                excluded+=1;continue
            compare(a[k],b[k],path+(k,))
    elif isinstance(a,list):
        assert len(a)==len(b)
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,path+(i,))
    elif type(a) is float:
        leaves+=1;diff=abs(a-b);max_diff=max(max_diff,diff);assert diff<=1e-10,(path,diff)
    else:assert a==b
compare(json.loads(Path('results/cases.json').read_text()),json.loads(Path('repeat/cases.json').read_text()))
report={'execution_context':'GitHub Actions' if os.environ.get('GITHUB_ACTIONS') else 'local','passed':True,'float_leaves':leaves,'max_abs_diff':max_diff,'tolerance':1e-10,'other_values':'exact','excluded_nonunique_wrong_fit_fields':excluded,'exclusion_scope':'Wrong-match transforms and their truth errors may vary across SVD backends; residual objectives and all conditional bounds remain checked.'}
Path('CLOUD_REPRODUCTION.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
