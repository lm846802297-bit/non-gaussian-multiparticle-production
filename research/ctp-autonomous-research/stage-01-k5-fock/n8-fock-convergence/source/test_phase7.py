from __future__ import annotations
import json
from pathlib import Path
import unittest
import numpy as np
import scipy.sparse as sp

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'src'
RES=ROOT/'results'/'phase7-cutoff-scan-001'
import sys
sys.path.insert(0,str(SRC))
import sd_residual
from phase7_fast_ops import make_hamiltonian_fast, projected_normal_ordered_cubic_fast
from ctp_sd_all_branches import build_branch_states as build_tree
from phase7_batched_ctp import build_branch_states_batched


def load(name):
    return json.loads((RES/name).read_text())


class PhaseVIIValidation(unittest.TestCase):
    def test_fast_hamiltonian_matches_reference(self):
        for k,n in ((1,4),(1,5),(2,4),(3,4)):
            old=sd_residual.make_hamiltonian(k,n,1.0,20.0)
            new=make_hamiltonian_fast(k,n,1.0,20.0)
            diff=(old[3]-new[3]).tocsr()
            self.assertLess(float(np.max(np.abs(diff.data))) if diff.nnz else 0.0,2e-14)
            self.assertLess(new[-1],2e-14)

    def test_fast_cubic_matches_reference(self):
        for k,n in ((1,4),(1,5),(2,4),(3,4)):
            old=sd_residual.make_hamiltonian(k,n,1.0,20.0)
            ref=sd_residual.projected_normal_ordered_cubic(old[0],old[1],old[2],1.0,20.0,0.7)
            fast=projected_normal_ordered_cubic_fast(old[0],old[1],old[2],1.0,20.0,0.7)
            diff=(ref-fast).tocsr()
            self.assertLess(float(np.max(np.abs(diff.data))) if diff.nnz else 0.0,2e-14)

    def test_batched_ctp_states_match_shared_prefix_tree(self):
        calc=sd_residual.Correlator(1,4,1.0,20.0,0.1,1.0)
        events=[(1.0,0.0),(0.5,1.0),(-0.5,2.0),(-1.0,3.0)]
        old=build_tree(calc,events,['phi']*4)
        new=build_branch_states_batched(calc,events,['phi']*4)
        errors=[np.linalg.norm(old[k]-new[k])/max(np.linalg.norm(old[k]),1e-300) for k in old]
        self.assertLess(max(errors),3e-14)

    def test_phase_vi_k1_all_forward_reproduction(self):
        d=load('K1-N5-forward.json')
        ref={
          'F4c':[3.6025117362229603e-06,1.4763629021977837e-05],
          'M33_projected':[-0.0007359671157709346,0.0010894685539474887],
          'connected_source':[-0.0007368122494631633,0.001089526490825901],
        }
        for key,x in ref.items():
            y=np.asarray(d[key]); x=np.asarray(x)
            self.assertLess(np.linalg.norm(y-x)/np.linalg.norm(x),3e-10)

    def test_k3_n6_all_ctp_pass(self):
        d=load('K3-N6-all16-strict.json')
        self.assertEqual(d['checks']['number_of_components'],16)
        self.assertLess(d['checks']['max_SD_relative_residual'],8e-6)
        self.assertLess(d['checks']['max_largest_time_F4c_residual'],1e-12)
        self.assertLess(d['checks']['max_F4c_complement_conjugation_error'],1e-14)
        self.assertLess(d['checks']['max_residual_complement_conjugation_error'],1e-14)

    def test_k3_n7_all_ctp_pass(self):
        d=load('K3-N7-all16.json')
        self.assertEqual(d['checks']['number_of_components'],16)
        self.assertLess(d['checks']['max_SD_relative_residual'],6e-6)
        self.assertLess(d['checks']['max_largest_time_F4c_residual'],1e-10)
        self.assertLess(d['checks']['max_F4c_complement_conjugation_error'],1e-14)
        self.assertLess(d['checks']['max_residual_complement_conjugation_error'],1e-14)

    def test_k3_n7_ctp_plusplus_matches_independent_all_forward_engine(self):
        ctp=load('K3-N7-all16.json')['components']['++++']
        fwd=load('K3-N7-forward-independent.json')
        for a,b,limit in (('F4c','F4c',1e-9),('M33','M33_projected',2e-11),
                          ('connected_composite_source','connected_source',2e-11)):
            x=np.asarray(ctp[a]); y=np.asarray(fwd[b])
            self.assertLess(np.linalg.norm(x-y)/np.linalg.norm(y),limit)

    def test_k3_fock_convergence_n6_to_n7_all_branches(self):
        n6=load('K3-N6-all16.json')['components']
        n7=load('K3-N7-all16.json')['components']
        for key,limit in (('F4c',2.2e-5),('M33',2.8e-6),('connected_composite_source',2.8e-6)):
            changes=[]
            for label in n6:
                a=np.asarray(n6[label][key]); b=np.asarray(n7[label][key])
                changes.append(np.linalg.norm(b-a)/np.linalg.norm(b))
            self.assertLess(max(changes),limit)

    def test_k4_fock_convergence(self):
        n5=load('K4-N5-forward-fockmatch.json')
        n6=load('K4-N6-forward-h00625.json')
        for key1,key2,limit in (('F4c','F4c',0.002),('M33_projected','M33_projected',5e-5),('connected_source','connected_source',5e-5)):
            a=np.asarray(n5[key1]); b=np.asarray(n6[key2])
            self.assertLess(np.linalg.norm(b-a)/np.linalg.norm(b),limit)

    def test_k4_time_stencil_stability(self):
        h1=load('K4-N6-forward-h00625.json')
        h2=load('K4-N6-forward-h003125.json')
        self.assertLess(np.linalg.norm(np.asarray(h1['F4c'])-np.asarray(h2['F4c']))/np.linalg.norm(h2['F4c']),1e-12)
        self.assertLess(np.linalg.norm(np.asarray(h1['connected_source'])-np.asarray(h2['connected_source']))/np.linalg.norm(h2['connected_source']),1e-12)
        self.assertLess(h2['SD_relative_residual'],h1['SD_relative_residual'])
        self.assertLess(h2['SD_relative_residual'],1e-5)

    def test_k5_fock_cutoff_not_yet_fully_converged(self):
        n4=load('K5-N4-forward.json')
        n5=load('K5-N5-forward-fockmatch.json')
        f=np.linalg.norm(np.asarray(n5['F4c'])-np.asarray(n4['F4c']))/np.linalg.norm(n5['F4c'])
        s=np.linalg.norm(np.asarray(n5['connected_source'])-np.asarray(n4['connected_source']))/np.linalg.norm(n5['connected_source'])
        self.assertLess(f,0.006)
        self.assertLess(s,0.001)
        self.assertGreater(f,0.004)

    def test_k1_to_k5_cutoff_scan_is_nonmonotonic(self):
        values=[]
        for k in range(1,6):
            d=load(f'K{k}-N5-forward.json')
            values.append((np.linalg.norm(d['F4c']),np.linalg.norm(d['connected_source'])))
        f=[x[0] for x in values]; s=[x[1] for x in values]
        self.assertGreater(f[1],f[0]); self.assertGreater(f[2],f[1]); self.assertLess(f[3],f[2]); self.assertGreater(f[4],f[3])
        self.assertGreater(s[1],s[0]); self.assertGreater(s[2],s[1]); self.assertLess(s[3],s[2]); self.assertGreater(s[4],s[3])

    def test_k6_n4_is_explicitly_exploratory(self):
        d=load('K6-N4-forward-exploratory.json')
        self.assertEqual(d['basis_dimension'],2380)
        self.assertGreater(d['SD_relative_residual'],1e-3)
        self.assertEqual(d['parameters']['Nmax'],4)


if __name__=='__main__':
    unittest.main(verbosity=2)
