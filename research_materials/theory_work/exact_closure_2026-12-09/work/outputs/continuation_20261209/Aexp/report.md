# A3.4 continuation report

The new tenth-band theorem proves divergence of both physical error measures at every fixed parameter in the whole tenth band, including the lower transition. The four actual primary zeros have nonzero second trace. The isolated first-band common-success point from the frozen evidence remains intact.

* `theorem_band10.md` gives the proof and the boundaries of coverage.
* `certified_prefix.c`, `certify.py`, `certify_traces.py`, `band10_locators.txt`, and `audit_J_grid.py` are its finite certificates, inputs and independent local-box check. `locate_roots.py` is an optional locator generator, and both endpoint signs are certified without trusting that generator.
* `band10_J.log`, `band10_cover.log` and `band10_traces.log` are outputs of a clean sequential run. The new fixed-grid bounds are strictly inside the old J bounds. As the positive root is interior to J by integer signs, J straddles the tenth-band lower boundary. Its strict lower sliver gives additional local exclusion below that band.
* `high_band_gaussian_window.md` and `continuum_pole.py` establish that for every sufficiently small positive \(h=\log\lambda\), there is a true finite slot of relative error at least \(\exp[(\log(1/h))^2/8192]\). This all-high-band lower bound on transient peaks, including ties, has different quantifiers from eventual failure at each fixed system.
* The remaining parent question is whether any \(1<\lambda<\mu_{10}\) outside the additional certified lower sliver can have eventual absolute or relative success. The entire continuous sign cover starts at 1.0682, just below \(\mu_{10}\); the new proof actually excludes all \([1.0682,\mu_{10})\) as well. All surviving unknown parameters therefore lie in \((1,1.0682)\). A uniform nonzero forward pairing through the range \(\log(1/h)\ll q\lesssim h^{-1}\) is outstanding. If both leading traces could vanish, the original higher matching conditions and absolute condition at matched ties would still apply.

Author proofs pending separate nonauthor reviews. The shared original ledger and source files have been kept byte-exact.
