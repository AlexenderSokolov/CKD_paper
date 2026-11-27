# D6 / Task E -- build rules
PY := python3 -I
TEX := paper_candidates.tex

.PHONY: all ledger figure checks pdf clean distclean

all: ledger figure checks pdf

ledger: claims.py make_claim_table.py
	$(PY) make_claim_table.py
	$(PY) build_paper_candidates.py --tex-only --no-checks

figure: make_figure.py
	$(PY) make_figure.py

checks: check_claims.py
	$(PY) check_claims.py

pdf: $(TEX) figures/fig_operator_gap.pdf
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	pdflatex -interaction=nonstopmode -halt-on-error $(TEX)

clean:
	rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk *.synctex.gz

distclean: clean
	rm -f paper_candidates.pdf figures/fig_operator_gap.pdf figures/fig_operator_gap_data.csv
	rm -f status_ledger.csv claims.json claim_evidence_table.md check_claims_results.json
