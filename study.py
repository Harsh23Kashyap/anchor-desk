"""Authored correspondence fixtures; not the PESTO registration pipeline."""
import argparse
import json
from pathlib import Path
import numpy as np

SHAPES = {
    'regular': [[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],
    'stretched': [[2,1,1],[2,-1,-1],[-2,1,-1],[-2,-1,1]],
    'flat': [[1,1,.1],[1,-1,-.1],[-1,1,-.1],[-1,-1,.1]],
    'thin': [[1,.1,.1],[1,-.1,-.1],[-1,.1,-.1],[-1,-.1,.1]],
    'skew': [[0,0,0],[2,.1,0],[.2,1,0],[.3,.2,.7]],
    'nearly-planar': [[0,0,0],[1,0,0],[0,1,0],[.3,.4,.00001]],
}
ORIGINS = [[0,0,0],[10,0,0],[0,100,0]]

def fit(x, y):
    u, _, vt = np.linalg.svd((x-x.mean(0)).T @ (y-y.mean(0)))
    r = vt.T @ np.diag([1,1,np.linalg.det(vt.T @ u.T)]) @ u.T
    return r, y.mean(0) - r @ x.mean(0)

def sample_rotation(rng):
    w,x,y,z = rng.normal(size=4); norm=np.sqrt(w*w+x*x+y*y+z*z)
    w,x,y,z = np.array([w,x,y,z])/norm
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                     [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
                     [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])

def measure(x,y,q,r,t,d,s):
    rh, th = fit(x,y)
    valid = bool(s > 8*d and np.linalg.matrix_rank(x-x.mean(0)) == 3)
    # Stable form of 2 sqrt(1-sqrt(1-u^2)); avoids cancellation at small u.
    b = 2*(4*d/s)/np.sqrt(1+np.sqrt(1-(4*d/s)**2)) if valid else None
    actual=float(np.linalg.norm((rh-r)@q+th-t))
    premise=bool(np.max(np.linalg.norm(y-(x@r.T+t),axis=1)) <= d+1e-12)
    return {'rotation':rh.tolist(),'translation':th.tolist(),
            'residual':float(np.linalg.norm(x@rh.T+th-y)),
            'premise':premise,'domain':valid,'actual_error':actual,
            'rotation_error':float(np.linalg.norm(r-rh)),
            'rotation_bound':float(b) if b is not None else None,
            'anchor_bound':float(d+b/np.sqrt(2)*np.linalg.norm(q-x.mean(0))) if valid else None,
            'separate_bound':float(d+b/np.sqrt(2)*(np.linalg.norm(q)+np.linalg.norm(x.mean(0)))) if valid else None}

def collect():
    rows=[]
    for shape, vertices in SHAPES.items():
        centered=np.array(vertices,dtype=float); centered-=centered.mean(0)
        svals=np.linalg.svd(centered.T,compute_uv=False)
        s=float(np.hypot(svals[1],svals[2]))
        for d in [.0001,.001,.01,.05]:
            for seed in range(8):
                rng=np.random.default_rng(seed)
                r=sample_rotation(rng);t=np.array([.2,-.1,.3])
                direction=rng.normal(size=(4,3));direction/=np.linalg.norm(direction,axis=1)[:,None]
                noise=direction*(d*rng.random(4)**(1/3))[:,None]
                for oi,origin in enumerate(ORIGINS):
                    x=centered+origin;y=x@r.T+t+noise;q=x.mean(0)+[.4,.2,.1]
                    row={'id':f'{shape}-{d:g}-{seed}-o{oi}','shape':shape,'noise':d,'seed':seed,'origin':oi,
                         'x':x.tolist(),'y':y.tolist(),'query':q.tolist(),'true_rotation':r.tolist(),
                         'true_translation':t.tolist(),'singular_values':svals.tolist(),'s':s,
                         'honest':measure(x,y,q,r,t,d,s),
                         'wrong':measure(x,np.roll(y,1,axis=0),q,r,t,d,s)}
                    rows.append(row)
    return {'scope':'576 authored four-correspondence fixtures; no real LiDAR; no full PESTO run','cases':rows}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',default='results');args=parser.parse_args()
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    (out/'cases.json').write_text(json.dumps(collect(),indent=2)+'\n')
    print('Saved 576 fixtures including wrong-match controls.')
