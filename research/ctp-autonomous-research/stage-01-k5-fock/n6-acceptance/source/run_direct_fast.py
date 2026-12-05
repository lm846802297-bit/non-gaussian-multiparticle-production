import json, pathlib, sys, time
ROOT=pathlib.Path('/mnt/data/phase7-k5-n6/phase7-original')
sys.path.insert(0,str(ROOT/'src'))
sys.path.insert(0,str(ROOT/'n6-acceptance/direct'))
import sd_residual as pin
import phase7_fast_ops as fast
pin.make_hamiltonian=fast.make_hamiltonian_fast
pin.projected_normal_ordered_cubic=fast.projected_normal_ordered_cubic_fast
from direct_moments import run
out=pathlib.Path('/mnt/data/phase7-k5-n6/results/k5-n6/direct-k5-n6.json')
t=time.time()
r=run(K=5,N=6,rtol=2e-10,atol=2e-12,max_step=.1,progress=lambda s,dt:print(f'[{dt:.1f}s] {s}',flush=True))
out.write_text(json.dumps(r,indent=2,sort_keys=True,allow_nan=False)+'\n')
print('DONE',time.time()-t,r['counts'],flush=True)
