
## 2026-11-22 — Phase V: multi-configuration connected four-point SD validation

- Evaluated the projected normal-ordered six-field composite source and connected four-point SD residual at three noncoincident all-forward spacetime configurations.
- Changed both spatial positions and the ordering of the three non-differentiated insertions while keeping the differentiated event latest.
- For each configuration, scanned centered time steps h=0.0125, 0.00625, 0.003125. Relative residuals decrease by factors close to four under h -> h/2, consistent with O(h^2) time-stencil error.
- Spatial finite differences at a=0.1 agree with the retained-mode spectral derivative at relative discrepancy about 8.22e-5.
- Repeated configuration B at Nmax=10; F4c, M33, and composite source change by less than 8e-9 relative to Nmax=8.
- Re-ran all three configurations through the committed single-configuration driver; all reported F4c, M33, source, and residual values match the aggregate results exactly.
- Combined Phase-IV and Phase-V test suite passes 12/12.
- Results remain Kcut=1 finite-mode, finite-volume and all-forward only. Other contour assignments, higher K, and continuum extrapolation remain open.