candidate only — drafted by an automated worker, **not reviewed by the co-authors**; do not insert
into `paper/` without approval. Uses `\ref`-style references only; all claims are proved in
`proof.md` (P1–P10).

---

We make explicit what the depth iteration of \eqref{eq:direct} fits.  For a prefix of length $T$,
the fixed point solves the lower-triangular system $K(c\odot r)=h$ with $h_t=\kappa_tc_ty_t$, hence
$v^*=y-C^{-1}K^{-1}\kappa Cy$.  Two consequences follow.  First, row scalings are invisible to the
fixed point: any positive diagonal $R$ satisfies $\mathrm{FP}(RA)=\mathrm{FP}(A)$.  Thus $L$ and
$\bar L$ share a fixed-point \emph{set} — but not an objective ($A$ is triangular, so no scalar
potential has these points as stationary points) and not their depth iterates.  Second, column
scalings are not invisible: the kernel correction $c_s=1/\kappa_s$ changes the fitted target from
$\kappa_ty_t$ to $y_t$, with exact difference
$v^{\mathrm{src}}-v^{\mathrm{raw}}=[K^{-1},\mathrm{diag}\,\kappa]\,y$, vanishing iff $\kappa$ is
constant or $K$ has no coupling.  This is the mechanism separating
Proposition~\ref{prop:counterexample} from Theorem~\ref{thm:budget}.  For the two-head construction,
the softmax normalizers agree for every $t$ if and only if the heads share a temperature and the
boundary score equals the self score; source normalization is precisely what makes the latter zero.
Under mismatch the fixed point gains $W^{-1}(R-I)\mathcal W\hat y$, i.e.
$(\rho_t-1)\sum_{s<t}L_{ts}y_s$, which disappears only to first order in $1/\tau$.

---

*Word count (body, LaTeX tokens counted conservatively as words): 228 / 250.*
