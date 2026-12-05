import json, numpy as np, pathlib, hashlib, platform, os, sys
root=pathlib.Path('/mnt/data/phase7-k5-n6')
r6=root/'results/k5-n6'; r7=root/'results/n7-acceptance'
a=json.load(open(r6/'cf4-k5-n6.json')); d=json.load(open(r6/'direct-k5-n6.json')); b=json.load(open(r7/'cf4-k5-n7.json')); d7=json.load(open(r7/'direct-k5-n7.json'))

def z(x): return complex(*x)
def compare_maps(x,y,keys):
 out={}
 for k in keys:
  diffs=[]
  for tag in sorted(x):
   u,v=z(x[tag][k]),z(y[tag][k]); diffs.append((tag,abs(u-v),abs(u-v)/max(abs(v),1e-300)))
  out[k]={'max_abs':max(q[1] for q in diffs),'max_relative':max(q[2] for q in diffs),'max_relative_branch':max(diffs,key=lambda q:q[2])[0]}
 return out
# CF4/direct same N6
cf4=a['runs'][1]['central_observables']
cf4_keys=['F4c','M33','connected_composite_source','M31_j1','M31_j2','M31_j3','F2_kl_23','F2_kl_13','F2_kl_12']
cf4_direct={}
for k in cf4_keys:
 cf4_direct[k]={}
 for tag in cf4:
  cf4_direct[k][tag]=[cf4[tag][k][0],cf4[tag][k][1]]
direct_map={tag:d['components'][tag] for tag in d['components']}
# normalized structures for direct fields; M31/F2 need flatten
for tag in direct_map:
 direct_map[tag]['M31_j1']=direct_map[tag]['M31']['01'];direct_map[tag]['M31_j2']=direct_map[tag]['M31']['02'];direct_map[tag]['M31_j3']=direct_map[tag]['M31']['03']
 direct_map[tag]['F2_kl_23']=direct_map[tag]['F2']['23'];direct_map[tag]['F2_kl_13']=direct_map[tag]['F2']['13'];direct_map[tag]['F2_kl_12']=direct_map[tag]['F2']['12']
cf4_by_tag={tag:{k:cf4[tag][k] for k in cf4_keys} for tag in cf4}
cf4_vs_direct=compare_maps(cf4_by_tag,direct_map,cf4_keys)
# N6 vs N7 at fine CF4 dt .05
n7=b['runs'][1]['central_observables']
n6=n7cmp=cf4
n6_vs_n7=compare_maps({tag:{k:cf4[tag][k] for k in ['F4c','M33','connected_composite_source']} for tag in cf4}, {tag:{k:n7[tag][k] for k in ['F4c','M33','connected_composite_source']} for tag in n7}, ['F4c','M33','connected_composite_source'])
# DOP853 direct N6 vs N7
n6d={tag:d['components'][tag] for tag in d['components']}; n7d={tag:d7['components'][tag] for tag in d7['components']}
for m in (n6d,n7d):
 for tag in m:
  m[tag]['M31_j1']=m[tag]['M31']['01'];m[tag]['M31_j2']=m[tag]['M31']['02'];m[tag]['M31_j3']=m[tag]['M31']['03']
  m[tag]['F2_kl_23']=m[tag]['F2']['23'];m[tag]['F2_kl_13']=m[tag]['F2']['13'];m[tag]['F2_kl_12']=m[tag]['F2']['12']
dop_n6_n7=compare_maps(n6d,n7d,cf4_keys)
# step refinement
step={}
for k in ['F4c','M33','connected_composite_source','analytic_residual']:
 vals=[]
 for tag in sorted(a['runs'][0]['central_observables']):
  x=z(a['runs'][0]['central_observables'][tag][k]);y=z(a['runs'][1]['central_observables'][tag][k]);vals.append(abs(x-y)/max(abs(y),1e-300))
 step[k]={'max_relative':max(vals)}
# time stencil residuals
stencil={}
for run in a['runs']:
 stencil[str(run['integrator_max_step'])]=[{ 'h':row['h'],'max_SD_relative_residual':row['max_relative'],'max_FD_minus_analytic_abs':row['max_fd_error']} for row in run['rows']]
report={'configuration':{'K':5,'N6_dimension':a['basis_dimension'],'N7_dimension':b['basis_dimension'],'Lambda_over_m':2*np.pi*5/20,'parameters':{k:a[k] for k in ['m','L','lambda0','T']},'events':a['events']},'cf4_vs_independent_DOP853_N6':cf4_vs_direct,'N6_vs_N7_CF4_dt005':n6_vs_n7,'N6_vs_N7_independent_DOP853':dop_n6_n7,'dt01_vs_dt005':step,'time_stencil':stencil,'N6_hermiticity_error':a['interaction_hermiticity_error'],'direct_checks':d['checks'],'direct_counts':d['counts'],'runtime_CF4':a['runtime'],'runtime_direct':d['runtime']}
out=r6/'k5-n6-analysis.json';out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,indent=2))
