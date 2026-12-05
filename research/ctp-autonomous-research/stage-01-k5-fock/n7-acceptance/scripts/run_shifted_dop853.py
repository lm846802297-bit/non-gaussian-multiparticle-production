import hashlib, json, os, platform, sys, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'phase7-original' / 'src'
DIRECT = ROOT / 'phase7-original' / 'n6-acceptance' / 'direct'
sys.path.insert(0, str(SRC))
sys.path.insert(0, str(DIRECT))
import direct_moments as dm
OUT = Path(__file__).resolve().parent / 'shifted-dop853'
OUT.mkdir(parents=True, exist_ok=True)
BASE_EVENTS = dm.EVENTS

# Reuse the exact same immutable K=5,N=7 projected operators across the six
# shifted-time integrations. Only the event time t1 changes.
original_make = dm.pin.make_hamiltonian
original_field = dm.pin.field_matrix
original_cubic = dm.pin.projected_normal_ordered_cubic
cache = {}
def make_cached(K,N,m,L):
    key=(K,N,m,L)
    if key not in cache:
        cache[key]=original_make(K,N,m,L)
    return cache[key]
def field_cached(modes,basis,index,m,L,x):
    key=('field',float(x))
    if key not in cache:
        cache[key]=original_field(modes,basis,index,m,L,x)
    return cache[key]
def cubic_cached(modes,basis,index,m,L,x):
    key=('cubic',float(x))
    if key not in cache:
        cache[key]=original_cubic(modes,basis,index,m,L,x)
    return cache[key]
dm.pin.make_hamiltonian=make_cached
dm.pin.field_matrix=field_cached
dm.pin.projected_normal_ordered_cubic=cubic_cached

sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
summary={'K':5,'Nmax':7,'method':'independent DOP853 chronological insertion paths',
         'solver':{'rtol':2e-10,'atol':2e-12,'max_step':0.1},
         'stencils':[0.00625,0.003125,0.0015625], 'samples':[],
         'runner_sha256':sha(Path(dm.__file__)), 'wrapper_sha256':sha(__file__),
         'environment':{'python':platform.python_version(),'numpy':np.__version__,
             'scipy':dm.scipy.__version__,'platform':platform.platform(),
             'machine':platform.machine(),'cpu_count':os.cpu_count()}}
start=time.monotonic()
for h in summary['stencils']:
    for sign in (-1,1):
        events=((1.0+sign*h,0.0), *BASE_EVENTS[1:])
        t0=time.monotonic()
        result=dm.run(K=5,N=7,events=events,rtol=2e-10,atol=2e-12,max_step=0.1)
        record={'K':5,'Nmax':7,'events':events,'h':h,'sign':sign,
            'F4c_by_branch':{label:c['F4c'] for label,c in result['components'].items()},
            'seven_primitive_moments_by_branch':{
                label:{'M33':c['M33'],'M31_01':c['M31']['01'],'M31_02':c['M31']['02'],
                       'M31_03':c['M31']['03'],'F2_23':c['F2']['23'],'F2_13':c['F2']['13'],
                       'F2_12':c['F2']['12']} for label,c in result['components'].items()},
            'runner_sha256':result['runner_sha256'],'operator_sha256':result['operator_sha256'],
            'runtime':result['runtime'],'counts':result['counts'],
            'elapsed_wall_seconds':time.monotonic()-t0}
        path=OUT/f'f4c-shift-h{h:g}-{sign:+d}.json'
        path.write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
        summary['samples'].append({'h':h,'sign':sign,'file':path.name,'sha256':sha(path),
                                   'wall_seconds':record['elapsed_wall_seconds']})
        print(f'completed h={h:g} sign={sign:+d} in {record["elapsed_wall_seconds"]:.2f}s',flush=True)
summary['total_wall_seconds']=time.monotonic()-start
(OUT/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print('ALL SIX SHIFTED SAMPLES COMPLETE',summary['total_wall_seconds'],flush=True)