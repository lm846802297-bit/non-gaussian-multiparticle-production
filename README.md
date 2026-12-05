# Non-Gaussian Multiparticle Production in Nonequilibrium Quantum Field Theory

**Research governance:** This repository adopts the shared standards pinned in [research/standards-lock.yaml](research/standards-lock.yaml). See the [Central Research Standards Index](https://github.com/lm846802297-bit/high-energy-theory-research/blob/14155487afc075d301fa7f6cf452c7bff137e869/docs/governance/CENTRAL_STANDARDS_INDEX.md). The project-specific QFT model, CTP conventions, out-mode observables, numerical methods, and physical validation remain local.

Research archive for the study of dynamically generated connected four-point correlations in a time-dependent interacting quantum field theory and their contribution to outgoing two-particle spectra.

**Repository name:** `non-gaussian-multiparticle-production`  
**Visibility:** public  
**Status:** active finite-volume research. The Phase IV–VI raw archive is byte-verified in main via PR #19. Phase VI core source/test/manifest and primary outputs are integrated via PR #6 (merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`); two supplementary outputs remain unavailable. Phase VI-A is integrated via PR #7 (merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`) with exact-byte provenance and a 6/6 independent regression replay. PR #8 now contains the original 31-file, 31,672-byte Phase VII archive in five byte-preserving Git blobs. All five blobs were fetched back from GitHub, individually verified, and reassembled to the exact original archive SHA-256. The source manifest passes 9/9 and native-output checksums pass 20/20. The archived test identity is `3dffa0f6...`; downstream N6/N7 records remain separate and should be reused.

## Research question

Starting from a specified initial density operator and an interacting quantum field theory, how are non-Gaussian connected correlations generated in real time, and how do they contribute to measurable inclusive multiparticle spectra?

The first controlled model is a real scalar field in 1+1 dimensions with a finite-duration, spatially homogeneous quartic interaction pulse,

\[
\mathcal L=\frac12(\partial\phi)^2-\frac12m^2\phi^2-
\frac{\lambda(t)}{4!}:\!\phi^4\!:\,.
\]

The initial state is the free Gaussian vacuum. The coupling is switched on and off smoothly so that free in/out particle operators are unambiguously defined.

## Primary observables

\[
N_1(k)=\langle a_k^\dagger a_k\rangle_{\rm out},
\qquad
N_2(k,q)=\langle a_k^\dagger a_q^\dagger a_q a_k\rangle_{\rm out}.
\]

For distinct modes, decompose

\[
N_2(k,q)=N_2^{\rm G}(k,q)+\kappa_4(k,q),
\]

where `N2_G` is the Wick reconstruction from all two-point contractions and `kappa4` is the connected four-operator cumulant. The central target is a controlled calculation of `kappa4` and its effect on the outgoing two-particle spectrum.

## Start here

1. [Project charter and scope](research/00-project-charter.md)
2. [Literature audit and novelty assessment](research/01-literature-audit.md)
3. [Model and asymptotic particle operators](theory/01-model-and-asymptotic-modes.md)
4. [Two-particle spectrum and cumulant decomposition](theory/02-two-particle-spectrum.md)
5. [Perturbative benchmark plan](theory/03-perturbative-benchmark.md)
6. [Research status](STATUS.md)
7. [Provenance and archival policy](provenance/README.md)
8. [Phase IV / Phase VI / Phase VI-A / Phase VII provenance integrity audit](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md)
9. [Bibliography](references/references.bib)

## Research workflow

Scientific question -> literature audit -> derivation -> analytic benchmark -> numerical implementation -> convergence and error analysis -> independent physical validation -> claim/evidence review -> pull request -> review -> merge.

No result is considered complete merely because code runs. Every numerical result must be tied to an exact source revision, input hashes, runtime environment, hardware, parameters, raw outputs, convergence evidence, and an independent physics check.

## Repository structure

- `research/`: scope, literature audit, novelty assessment, decisions, and research log.
- `theory/`: derivations and mathematical conventions.
- `references/`: BibTeX records and literature notes.
- `src/`: numerical and symbolic source code.
- `tests/`: analytic limits, regression tests, and independent checks.
- `data/raw/`: immutable input data; never overwrite original inputs.
- `data/processed/`: derived datasets with provenance.
- `results/`: native numerical outputs and run manifests.
- `figures/`: generated figures with source scripts and metadata.
- `provenance/`: environment snapshots, hashes, and archival rules.

## Scientific status boundary

The main branch contains finite-volume, finite-mode theory and numerical records for the leading-order Keldysh benchmark, CTP hierarchy, connected four-point Schwinger-Dyson validation, Phase VI core, and Phase VI-A. The Phase IV–VI raw archive is byte-verified in Git. Phase VI still has two supplementary outputs unavailable. PR #8 preserves the complete original Phase VII archive as five Git blobs; GitHub readback and reassembly SHA-256 checks pass, and its internal source and native-output checksum manifests pass 9/9 and 20/20. Momentum-cutoff convergence and continuum/infinite-volume extrapolation remain open.

**Research governance:** This repository adopts the shared standards pinned in [research/standards-lock.yaml](research/standards-lock.yaml). See the [Central Research Standards Index](https://github.com/lm846802297-bit/high-energy-theory-research/blob/14155487afc075d301fa7f6cf452c7bff137e869/docs/governance/CENTRAL_STANDARDS_INDEX.md). The project-specific QFT model, CTP conventions, out-mode observables, numerical methods, and physical validation remain local.

Research archive for the study of dynamically generated connected four-point correlations in a time-dependent interacting quantum field theory and their contribution to outgoing two-particle spectra.

**Repository name:** `non-gaussian-multiparticle-production`  
**Visibility:** public  
**Status:** active finite-volume research. The Phase IV–VI raw archive is byte-verified in main via PR #19. Phase VI core source/test/manifest and primary outputs are integrated via PR #6 (merge commit `ea90774d5866150c22545a96f2e2c90f9d90863e`); two supplementary outputs remain unavailable. Phase VI-A is integrated via PR #7 (merge commit `66aa27f31e824348198a7abe58c340c15a23f0a7`) with exact-byte provenance and a 6/6 independent regression replay. PR #8 now contains the original 31-file, 31,672-byte Phase VII archive in five byte-preserving Git blobs. All five blobs were fetched back from GitHub, individually verified, and reassembled to the exact original archive SHA-256. The source manifest passes 9/9 and native-output checksums pass 20/20. The archived test identity is `3dffa0f6...`; downstream N6/N7 records remain separate and should be reused.

## Research question

Starting from a specified initial density operator and an interacting quantum field theory, how are non-Gaussian connected correlations generated in real time, and how do they contribute to measurable inclusive multiparticle spectra?

The first controlled model is a real scalar field in 1+1 dimensions with a finite-duration, spatially homogeneous quartic interaction pulse,

\[
\mathcal L=\frac12(\partial\phi)^2-\frac12m^2\phi^2-
\frac{\lambda(t)}{4!}:\!\phi^4\!:\,.
\]

The initial state is the free Gaussian vacuum. The coupling is switched on and off smoothly so that free in/out particle operators are unambiguously defined.

## Primary observables

\[
N_1(k)=\langle a_k^\dagger a_k\rangle_{\rm out},
\qquad
N_2(k,q)=\langle a_k^\dagger a_q^\dagger a_q a_k\rangle_{\rm out}.
\]

For distinct modes, decompose

\[
N_2(k,q)=N_2^{\rm G}(k,q)+\kappa_4(k,q),
\]

where `N2_G` is the Wick reconstruction from all two-point contractions and `kappa4` is the connected four-operator cumulant. The central target is a controlled calculation of `kappa4` and its effect on the outgoing two-particle spectrum.

## Start here

1. [Project charter and scope](research/00-project-charter.md)
2. [Literature audit and novelty assessment](research/01-literature-audit.md)
3. [Model and asymptotic particle operators](theory/01-model-and-asymptotic-modes.md)
4. [Two-particle spectrum and cumulant decomposition](theory/02-two-particle-spectrum.md)
5. [Perturbative benchmark plan](theory/03-perturbative-benchmark.md)
6. [Research status](STATUS.md)
7. [Provenance and archival policy](provenance/README.md)
8. [Phase IV / Phase VI / Phase VI-A / Phase VII provenance integrity audit](provenance/PHASE4_PHASE6_INTEGRITY_AUDIT_2026-12-05.md)
9. [Bibliography](references/references.bib)

## Research workflow

Scientific question -> literature audit -> derivation -> analytic benchmark -> numerical implementation -> convergence and error analysis -> independent physical validation -> claim/evidence review -> pull request -> review -> merge.

No result is considered complete merely because code runs. Every numerical result must be tied to an exact source revision, input hashes, runtime environment, hardware, parameters, raw outputs, convergence evidence, and an independent physics check.

## Repository structure

- `research/`: scope, literature audit, novelty assessment, decisions, and research log.
- `theory/`: derivations and mathematical conventions.
- `references/`: BibTeX records and literature notes.
- `src/`: numerical and symbolic source code.
- `tests/`: analytic limits, regression tests, and independent checks.
- `data/raw/`: immutable input data; never overwrite original inputs.
- `data/processed/`: derived datasets with provenance.
- `results/`: native numerical outputs and run manifests.
- `figures/`: generated figures with source scripts and metadata.
- `provenance/`: environment snapshots, hashes, and archival rules.

## Scientific status boundary

The main branch contains finite-volume, finite-mode theory and numerical records for the leading-order Keldysh benchmark, CTP hierarchy, connected four-point Schwinger-Dyson validation, Phase VI core, and Phase VI-A. The Phase IV–VI raw archive is byte-verified in Git. Phase VI still has two supplementary outputs unavailable. Phase VII's three optimized source modules are present in PR #8 and match the reconciled source blobs; the exact archived test and all 20 native-output checksums are now verified locally; those files still need to be committed and round-trip verified in Git before merge. Momentum-cutoff convergence and continuum/infinite-volume extrapolation remain open.