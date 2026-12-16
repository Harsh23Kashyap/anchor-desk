"""Recompute from saved coordinates; no import of collector or its bound helper."""
import json
import sys
from pathlib import Path
import numpy as np

data=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'results/cases.json').read_text()); rows=data['cases']
assert len(rows)==576 and len({r['id'] for r in rows})==576
largest=0.; valid_count=0; wrong_failed=0
for row in rows:
    x=np.array(row['x']); y=np.array(row['y']); q=np.array(row['query'])
    r=np.array(row['true_rotation']); t=np.array(row['true_translation']); d=row['noise']
    assert np.allclose(r.T@r,np.eye(3),atol=1e-12) and abs(np.linalg.det(r)-1)<1e-12
    svals=np.sqrt(np.maximum(np.linalg.eigvalsh((x-x.mean(0)).T@(x-x.mean(0))),0))[::-1]
    s=float(np.sqrt(svals[1]**2+svals[2]**2))
    domain=bool(s>8*d and np.linalg.matrix_rank(x-x.mean(0))==3)
    for label,yy in [('honest',y),('wrong',np.roll(y,1,axis=0))]:
        saved=row[label]
        # Opposite covariance orientation from collector's SVD.
        u,_,vt=np.linalg.svd((yy-yy.mean(0)).T@(x-x.mean(0)))
        rr=u@np.diag([1,1,np.linalg.det(u@vt)])@vt;tt=yy.mean(0)-rr@x.mean(0)
        premise=bool(np.max(np.linalg.norm(yy-x@r.T-t,axis=1))<=d+1e-12)
        assert premise==saved['premise'] and domain==saved['domain']
        saved_r=np.array(saved['rotation']);saved_t=np.array(saved['translation'])
        assert np.allclose(saved_r.T@saved_r,np.eye(3),atol=1e-12)
        assert abs(np.linalg.det(saved_r)-1)<1e-12
        assert np.linalg.norm(saved_t-(yy.mean(0)-saved_r@x.mean(0)))<1e-10
        independent_residual=np.linalg.norm(x@rr.T+tt-yy)
        checks={'actual_error':np.linalg.norm(saved_r@q+saved_t-r@q-t),
                'rotation_error':np.linalg.norm(saved_r-r),'residual':independent_residual}
        if domain:
            # High precision cancellation-resistant scalar check, separate formula.
            v=np.longdouble(4*d)/np.longdouble(s)
            b=float(2*np.sqrt(1-np.sqrt(1-v*v)))
            checks.update(rotation_bound=b,anchor_bound=d+b/np.sqrt(2)*np.linalg.norm(q-x.mean(0)),
                          separate_bound=d+b/np.sqrt(2)*(np.linalg.norm(q)+np.linalg.norm(x.mean(0))))
            if premise:
                valid_count+=1
                assert saved['actual_error'] <= saved['anchor_bound']+1e-10
                assert saved['rotation_error']<=saved['rotation_bound']+1e-10
                assert saved['anchor_bound']<=saved['separate_bound']+1e-10
        else:
            assert all(saved[k] is None for k in ['rotation_bound','anchor_bound','separate_bound'])
        for key,value in checks.items():
            diff=abs(float(value)-saved[key]);largest=max(largest,diff)
            assert diff<=1e-10,(row['id'],label,key,diff)
        if label=='wrong' and not premise:wrong_failed+=1
# Paired-origin comparison: same centered sample/rotation, q shifts with origin.
for i in range(0,len(rows),3):
    group=rows[i:i+3]
    for a in group[1:]:
        for key in ['actual_error','rotation_error','anchor_bound']:
            first=group[0]['honest'][key];other=a['honest'][key]
            if first is not None: assert abs(first-other)<=1e-10
report={'cases':len(rows),'independent_numeric_max_abs_diff':largest,
        'admissible_honest_cases':valid_count,'wrong_match_premise_failures':wrong_failed,
        'coverage':'conditional authored fixtures only; not unknown-match certification','passed':True}
Path('VALIDATION.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
