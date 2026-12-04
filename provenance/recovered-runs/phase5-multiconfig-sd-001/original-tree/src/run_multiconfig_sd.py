#!/usr/bin/env python3
"""Reproduce the Phase-V multi-configuration SD residual scan.

Uses the archived Phase-IV sd_residual.Correlator implementation without
modifying it. All configurations keep Kcut=1 and the same finite regulator.
"""
from __future__ import annotations
import argparse, hashlib, json, os, platform, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
from sd_residual import Correlator, pulse

CONFIGS = {
    'A_reference': [(1.0,0.0),(0.5,1.0),(-0.5,2.0),(-1.0,3.0)],
    'B_reordered_times': [(1.1,0.7),(0.2,1.4),(-0.9,2.7),(-0.3,4.1)],
    'C_shifted_space': [(0.9,-0.5),(-0.7,0.8),(0.4,2.1),(-0.1,3.4)],
}

def run_config(name, events, nmax=8, h_values=(0.0125,0.00625,0.003125), a=0.1):
    started=time.time()
    calc=Correlator(1,nmax,1.0,20.0,0.1,1.0,2e-9,2e-11,0.02)
    e=[tuple(x) for x in events]
    first=e[0]
    f0,_=calc.F4(e)
    source,m33,terms=calc.source(e)
    dxx=calc.F4_dxx_first(e)
    xp=[(first[0],first[1]+a),*e[1:]]
    xm=[(first[0],first[1]-a),*e[1:]]
    fxp,_=calc.F4(xp); fxm,_=calc.F4(xm)
    dxx_fd=(fxp-2*f0+fxm)/(a*a)
    rows=[]
    for h in h_values:
        ep=[(first[0]+h,first[1]),*e[1:]]
        em=[(first[0]-h,first[1]),*e[1:]]
        fp,_=calc.F4(ep); fm,_=calc.F4(em)
        dtt=(fp-2*f0+fm)/(h*h)
        kinetic=dtt-dxx+f0
        source_term=pulse(first[0],0.1,1.0)*source/6.0
        residual=kinetic+source_term
        denom=abs(kinetic)+abs(source_term)+1e-30
        rows.append({
            'h':h,'F4c':[float(f0.real),float(f0.imag)],
            'M33':[float(m33.real),float(m33.imag)],
            'M31_F2_terms':[[float(z.real),float(z.imag)] for z in terms],
            'connected_composite_source':[float(source.real),float(source.imag)],
            'dtt_F4c':[float(dtt.real),float(dtt.imag)],
            'dxx_F4c_spectral':[float(dxx.real),float(dxx.imag)],
            'dxx_F4c_finite_difference':[float(dxx_fd.real),float(dxx_fd.imag)],
            'spatial_fd_vs_spectral_relative':float(abs(dxx_fd-dxx)/max(abs(dxx),1e-30)),
            'kinetic_term':[float(kinetic.real),float(kinetic.imag)],
            'source_term':[float(source_term.real),float(source_term.imag)],
            'SD_residual':[float(residual.real),float(residual.imag)],
            'SD_residual_abs':float(abs(residual)),
            'SD_relative_residual':float(abs(residual)/denom),
        })
    return {
        'events':[[float(t),float(x)] for t,x in events],
        'Kcut':1,'Nmax':nmax,'basis_dimension':len(calc.basis),
        'hamiltonian_hermiticity_error':float(calc.herm),
        'out_vacuum_norm':float(np.vdot(calc.vac_out,calc.vac_out).real),
        'normal_order_delta':float(calc.delta),'spatial_fd_a':a,
        'spatial_fd_vs_spectral_relative':float(abs(dxx_fd-dxx)/max(abs(dxx),1e-30)),
        'stencils':rows,'moment_cache_entries':len(calc.cache),
        'elapsed_seconds':time.time()-started,
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--config',choices=CONFIGS,required=True)
    p.add_argument('--nmax',type=int,default=8)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    started=time.time()
    result=run_config(args.config,CONFIGS[args.config],nmax=args.nmax)
    result['runtime']={'python':sys.version,'numpy':np.__version__,'platform':platform.platform(),
      'machine':platform.machine(),'processor':platform.processor(),'cpu_count':os.cpu_count(),
      'OPENBLAS_NUM_THREADS':os.environ.get('OPENBLAS_NUM_THREADS'),'OMP_NUM_THREADS':os.environ.get('OMP_NUM_THREADS')}
    result['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['elapsed_total_seconds']=time.time()-started
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': main()