import json
import unittest
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'results'/'phase5-multiconfig-sd-001'/'multi-config-results.json').read_text())

class MultiConfigurationSDTests(unittest.TestCase):
    def test_three_noncoincident_configurations_recorded(self):
        self.assertEqual(set(DATA['results']),{'A_reference','B_reordered_times','C_shifted_space'})
        for item in DATA['results'].values():
            events=item['events']
            self.assertEqual(len(events),4)
            self.assertEqual(len({t for t,x in events}),4)
            self.assertGreater(events[0][0],max(t for t,x in events[1:]))
    def test_second_order_time_stencil_scaling(self):
        for item in DATA['results'].values():
            r=np.array([x['SD_relative_residual'] for x in item['stencils']])
            self.assertTrue(np.all(r[1:]<r[:-1]))
            ratios=r[:-1]/r[1:]
            self.assertTrue(np.all((ratios>3.8)&(ratios<4.3)))
    def test_independent_fock_cutoff_check_for_reordered_case(self):
        r8=DATA['results']['B_reordered_times']['stencils'][1]
        r10=json.loads((ROOT/'results'/'phase5-multiconfig-sd-001'/'reproduced-B-Nmax10.json').read_text())
        self.assertLess(abs(r10['stencils'][1]['SD_relative_residual']-r8['SD_relative_residual'])/r8['SD_relative_residual'],2e-3)
    def test_spatial_finite_difference_crosscheck(self):
        for item in DATA['results'].values():
            self.assertLess(item['spatial_fd_vs_spectral_relative'],1e-4)
    def test_standalone_reproduction_matches_aggregate_exactly(self):
        for name in DATA['results']:
            raw=DATA['results'][name]
            rerun=json.loads((ROOT/'results'/'phase5-multiconfig-sd-001'/f'reproduced-{name}.json').read_text())
            self.assertEqual([x['SD_relative_residual'] for x in raw['stencils']], [x['SD_relative_residual'] for x in rerun['stencils']])
            for key in ('F4c','M33','connected_composite_source'):
                self.assertEqual(raw['stencils'][1][key],rerun['stencils'][1][key])
    def test_norm_and_hermiticity(self):
        for item in DATA['results'].values():
            self.assertLess(abs(item['out_vacuum_norm']-1),1e-10)
            self.assertLess(item['hamiltonian_hermiticity_error'],1e-14)

if __name__=='__main__': unittest.main()