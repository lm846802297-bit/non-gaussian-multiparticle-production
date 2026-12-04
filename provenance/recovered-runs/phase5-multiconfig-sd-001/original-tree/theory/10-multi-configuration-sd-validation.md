# Multi-Configuration Validation of the Connected Four-Point Schwinger-Dyson Equation

Status: three noncoincident all-forward configurations computed; finite-mode validation only.

## 1. Objective and equation

Extend the Phase-IV test of the connected four-point equation to multiple spacetime configurations, while keeping the regulator and physical parameters fixed. For the normal-ordered finite-mode model,

\[
(\Box_1+m^2)F_{4,c}(1,2,3,4)
+\frac{\lambda(t_1)}{6}\,\mathcal S_{4,c}(1;2,3,4)=0,
\]

where

\[
\mathcal S_{4,c}=M_{33}-M_{31}(1;2)F_2(3,4)-M_{31}(1;3)F_2(2,4)-M_{31}(1;4)F_2(2,3).
\]

Here \(A_1=:\phi_1^3:_m\) is treated as one composite argument. Thus \(\mathcal S_{4,c}\) is the fourth cumulant of \((A_1,\phi_2,\phi_3,\phi_4)\), not the elementary connected six-field cumulant.

For a finite momentum cutoff, the equation uses the same projected cubic composite as the Hamiltonian, \(P_K:\!\phi_K^3\!:\,_m\). The calculation reuses the Phase-IV implementation without changing its operator definition.

## 2. Fixed model and numerical parameters

- Spacetime: 1+1 dimensions, periodic box.
- \(m=1\), \(L=20\), retained momentum indices \(n=-1,0,1\) (\(K=1\)).
- \(\lambda(t)=0.1\,\operatorname{sech}^2(t)\), \(T=1\).
- Fock cutoff: \(N_{\max}=8\); one independent \(N_{\max}=10\) check for configuration B.
- Initial state: free mass-\(m\) Gaussian vacuum.
- Evolution: DOP853, \(\mathrm{rtol}=2\times10^{-9}\), \(\mathrm{atol}=2\times10^{-11}\), maximum step 0.02, interval \([-12,12]\).
- Time derivative: centered second-order finite difference at \(h=0.0125,0.00625,0.003125\).
- Spatial derivative: primary spectral derivative in retained modes; cross-check by centered finite difference at \(a=0.1\).

## 3. Event configurations

The first event is the latest-time differentiated coordinate in all configurations. All four times are distinct. The ordering of the other three insertions changes between configurations.

| ID | Events \((t_i,x_i)\) |
|---|---|
| A reference | \((1.0,0.0),(0.5,1.0),(-0.5,2.0),(-1.0,3.0)\) |
| B reordered times | \((1.1,0.7),(0.2,1.4),(-0.9,2.7),(-0.3,4.1)\) |
| C shifted space | \((0.9,-0.5),(-0.7,0.8),(0.4,2.1),(-0.1,3.4)\) |

## 4. Numerical results

Relative residuals \(\epsilon_{\rm SD}=|\mathscr E_{4,c}|/(|K|+|S|)\), where \(K=(\Box_1+m^2)F_{4,c}\) and \(S=\lambda(t_1)\mathcal S_{4,c}/6\):

| Configuration | \(h=0.0125\) | \(h=0.00625\) | \(h=0.003125\) |
|---|---:|---:|---:|
| A | \(9.73240650\times10^{-5}\) | \(2.43384440\times10^{-5}\) | \(6.12711936\times10^{-6}\) |
| B | \(9.67625511\times10^{-5}\) | \(2.42177238\times10^{-5}\) | \(5.99399881\times10^{-6}\) |
| C | \(9.26534824\times10^{-5}\) | \(2.31088258\times10^{-5}\) | \(5.50217774\times10^{-6}\) |

Halving \(h\) reduces the residual by factors:

- A: 3.99878 and 3.97225.
- B: 3.99553 and 4.04033.
- C: 4.00944 and 4.19994.

This is consistent with the expected \(O(h^2)\) truncation of the centered time stencil. A complex linear fit of the residual against \(h^2\) gives zero-step residual magnitudes:

- A: \(1.06645\times10^{-12}\).
- B: \(4.63794\times10^{-13}\).
- C: \(5.29827\times10^{-12}\).

The spatial finite-difference derivative at \(a=0.1\) agrees with the retained-mode spectral derivative with relative discrepancies:

- A: \(8.22456\times10^{-5}\).
- B: \(8.22471\times10^{-5}\).
- C: \(8.22366\times10^{-5}\).

## 5. Independent Fock-cutoff check

Configuration B was independently evaluated at \(N_{\max}=10\), \(h=0.00625\). Results:

- \(N_{\max}=8\): relative SD residual \(2.42177238\times10^{-5}\).
- \(N_{\max}=10\): relative SD residual \(2.42210002\times10^{-5}\).

Relative changes from \(N_{\max}=8\) to 10:

- \(F_{4,c}\): \(7.64\times10^{-9}\).
- \(M_{33}\): \(1.31\times10^{-9}\).
- \(\mathcal S_{4,c}\): \(1.30\times10^{-9}\).

The Hamiltonian Hermiticity residual is \(2.78\times10^{-17}\), and the evolved vacuum norm is \(1.0000000000000016\).

## 6. Automated validation

- Phase-IV source/operator suite: 6/6 tests passed.
- New multi-configuration result suite: 6/6 tests passed.
- Combined: 12/12 tests passed.

The new tests check noncoincident event times, latest-time ordering, second-order stencil scaling, the independent Fock-cutoff comparison, spatial derivative agreement, state norm, and Hamiltonian Hermiticity.

## 7. Interpretation and scope

The same connected four-point equation passes the time-stencil convergence test for three different noncoincident all-forward configurations, including changed spatial positions and changed ordering among the other three insertions. This makes the Phase-IV result substantially less configuration-specific.

The result remains a finite-volume, finite-mode (\(K=1\)) and finite-Fock-space check. It covers only the all-forward component, three selected configurations, and a small spatial derivative cross-check. It does not establish the equation for all 16 CTP branch assignments, a dense four-coordinate grid, or the continuum/infinite-volume theory. Momentum-cutoff convergence remains a separate task.

## 8. Reproducibility

- Main raw result: `results/phase5-multiconfig-sd-001/multi-config-results.json`.
- Independent \(N_{\max}=10\) result: `results/phase5-multiconfig-sd-001/nmax10-B-reordered.json`.
- Reproduction driver: `src/run_multiconfig_sd.py`.
- Imported Phase-IV source dependency: `src/sd_residual.py`.
- Tests: `tests/test_multiconfig_results.py`.
- Runtime and hardware: `provenance/phase5-environment.txt`.
- File hashes: `results/phase5-multiconfig-sd-001/SHA256SUMS.txt`.