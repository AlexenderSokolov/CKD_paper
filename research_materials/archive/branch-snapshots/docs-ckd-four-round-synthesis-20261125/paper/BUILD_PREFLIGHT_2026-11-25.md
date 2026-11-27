# Author-source LaTeX build preflight (2026-11-25)

## Scope
Strictly non-mathematical maintenance; no theorem, proof, figure, CSV or bibliography entry changed.

Changes to `paper/ckd_two_lag_revised.tex`:
1. Remove the stray trailing `\\\\` after the `\\title{...}` command that caused `There's no line here to end`.
2. Make `pdftitle` match the printed title.
3. Clear the previously hard-coded `pdfauthor` metadata in preparation for an anonymous conference submission.

The unmodified author version is preserved in Git history and the `paper/SOURCE_IMPORT_MANIFEST.json` snapshot.

## Local verification
- TeX engine: `/usr/bin/pdflatex` from installed TeX Live.
- Command: `pdflatex -interaction=nonstopmode -halt-on-error -file-line-error ckd_two_lag_revised.tex` (run twice on the working copy).
- Result: **exit 0**, 7-page PDF, no LaTeX errors; PDF metadata author empty and PDF title matches printed title.
- **Important remaining caveat:** `bibtex` is absent in this working environment. The TeX passes therefore report unresolved `natbib` citations. A complete `pdflatex → bibtex → pdflatex ×2` check has **not** yet passed.
- The file still uses `article` class, not the final official ICML 2027 style. Do not claim submission-template compliance based on this build.

## Next acceptance checks
- Install/use a complete TeX toolchain with `bibtex`, compile full references and check unresolved cites and page layout.
- Port to the official ICML template only after obtaining that version, preserving the current original snapshot.
- Keep unpublished manuscript metadata anonymous for circulation unless authorized by coauthors.
