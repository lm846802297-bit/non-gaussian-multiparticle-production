import json, math, hashlib
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[2]
outdir=Path(__file__).resolve().parent
cf4=json.loads((outdir/'cf4-k5-n7.json').read_text())
direct=json.loads((outdir/'direct-k5-n7.json').read_text())
baseline=json.loads((outdir/'inputs'/'k5-n7.json').read_text())
vecs=[json.loads((outdir/f'vector-bridge-dt{dt}.json').read_text()) for dt in (.1,.05)]

def c(z): return complex(z[0],z[1])
def cmp(a,b):
    d=abs(a-b); s=abs(b)
    return d, d/s if s else None

# Independent DOP853 seven primitive moments vs CF4 at each propagation step.
primitive={}
for dt,run in zip((.1,.05),cf4['runs']):
    rows={}
    for label,dc in direct['components'].items():
        cc=run['central_observables'][label]
        pairs={
          'M33':(c(dc['M33']),c(cc['M33'])),
          'M31_01':(c(dc['M31']['01']),c(cc['M31_j1'])),
          'M31_02':(c(dc['M31']['02']),c(cc['M31_j2'])),
          'M31_03':(c(dc['M31']['03']),c(cc['M31_j3'])),
          'F2_23':(c(dc['F2']['23']),c(cc['F2_kl_23'])),
          'F2_13':(c(dc['F2']['13']),c(cc['F2_kl_13'])),
          'F2_12':(c(dc['F2']['12']),c(cc['F2_kl_12']))}
        rows[label]={}
        for key,(x,y) in pairs.items():
            da,rel=cmp(x,y); rows[label][key]={'abs':da,'relative':rel}
    primitive[str(dt)]={key:{'max_abs':max(v[key]['abs'] for v in rows.values()),
        'max_relative':max(v[key]['relative'] for v in rows.values() if v[key]['relative'] is not None)}
        for key in next(iter(rows.values()))}

# Reconstruct d2F4c from the six independent DOP853 shifted-time records.
shiftroot=outdir/'shifted-dop853'
shifted={}
for h in (.00625,.003125,.0015625):
    bysign={}
    for sign in (-1,1):
        q=json.loads((shiftroot/f'f4c-shift-h{h:g}-{sign:+d}.json').read_text())
        bysign[sign]={k:c(v) for k,v in q['F4c_by_branch'].items()}
    shifted[h]=bysign
central={k:c(v['F4c']) for k,v in baseline['rows'][0]['components'].items()}
ref_run=cf4['runs'][1]  # fine CF4 max-step = 0.05
obs=ref_run['central_observables']
derivative={}
for h in (.00625,.003125,.0015625):
    bybranch={}
    for label,f0 in central.items():
        fp=shifted[h][1][label]; fm=shifted[h][-1][label]
        d2=(fp-2*f0+fm)/(h*h)
        d2cf4=c(obs[label]['analytic_dtt_F4c'])
        dx=c(obs[label]['dxx_F4c'])
        src=c(obs[label]['source_term'])
        box=d2-dx+f0
        residual=box+src
        scale=abs(box)+abs(src)+1e-30
        bybranch[label]={'d2F4c_DOP853_shifted': [d2.real,d2.imag],
                         'd2F4c_CF4_analytic': [d2cf4.real,d2cf4.imag],
                         'abs_diff_vs_CF4_analytic':abs(d2-d2cf4),
                         'relative_diff_vs_CF4_analytic':abs(d2-d2cf4)/max(abs(d2cf4),1e-30),
                         'shifted_DOP853_SD_residual': [residual.real,residual.imag],
                         'shifted_DOP853_SD_relative':abs(residual)/scale}
    derivative[str(h)]={'max_abs_d2_difference':max(x['abs_diff_vs_CF4_analytic'] for x in bybranch.values()),
        'max_relative_d2_difference':max(x['relative_diff_vs_CF4_analytic'] for x in bybranch.values()),
        'max_shifted_SD_relative':max(x['shifted_DOP853_SD_relative'] for x in bybranch.values()),
        'branches':bybranch}

# N6-to-N7 and single-vector bridge outputs.
vector_summary={str(v['integrator_max_step']):{
  'max_state_l2_error':v['max_state_l2_error'],
  'max_moment_abs_error':v['max_moment_abs_error'],
  'propagation_calls':v['propagation_calls']} for v in vecs}

report={'K':5,'Nmax':7,'basis_dimension':baseline['basis_dimension'],
 'source_sha256':{
  'phase7_fast_ops.py':'0daf7573ae92d7f16db3f50ae6f6720c4ed399a870eaaa9b6a37c9a6307bb4c8',
  'phase7_batched_ctp.py':'556131a16e55d1af80d3e2b9b345d50a84c910a97133c6c594df21b83409ee91',
  'phase7_forward_batched.py':'c97a228745da7613ef95b5c6f585dd7f4d3fb29fb1161c9c0ee9c2b7e2ab558d',
  'sd_residual.py':'07271361d953af17b2973ee3fd26b6dd637ae84da401b9bcea92a0e4dc8c4bef'},
 'CF4_vs_archived_DOP853':{str(r['integrator_max_step']):{
    k:{'max_relative':v['max_relative'],'max_abs':v['max_abs']} for k,v in r['DOP853_central_comparison'].items()}
    for r in cf4['runs']},
 'independent_DOP853_vs_archived_DOP853':direct['archived_comparison']['check'],
 'independent_DOP853_vs_CF4_seven_primitive_moments':primitive,
 'single_vector_bridge':vector_summary,
 'shifted_DOP853_second_derivative':derivative}
(outdir/'n7-acceptance-analysis.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print('CF4 vs archived DOP853')
for dt,v in report['CF4_vs_archived_DOP853'].items(): print(dt,v)
print('independent DOP853 vs archived DOP853')
for k,v in report['independent_DOP853_vs_archived_DOP853'].items(): print(k,v['max_relative'],v['max_absolute'])
print('independent DOP853 vs CF4 raw moments')
for dt,v in primitive.items(): print(dt,v)
print('vector bridge',vector_summary)
print('shifted derivative')
for h,v in derivative.items(): print(h,'max d2 abs',v['max_abs_d2_difference'],'max d2 rel',v['max_relative_d2_difference'],'max SD rel',v['max_shifted_SD_relative'])