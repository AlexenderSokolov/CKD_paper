#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build PRIOR_ART_MATRIX.csv for Round 04 / T2.

Single source of truth for the matrix. Every row was derived from a full-text read
except the rows whose evidence_depth == "not-reviewed"; those carry
relation_label == "unverified" by construction (checked at the bottom).

Usage:  python -I build_matrix.py
"""
import csv
import os
import sys

FIELDS = [
    "work_id", "work", "year", "venue", "identifier", "pages_read",
    "location", "assumptions", "stated_conclusion", "claim",
    "relation_label", "evidence_depth", "difference_from_manuscript",
    "likely_reject_sentence",
]

W1 = "Sander & Peyre 2025, Universality of Transformers for Next-Token Prediction"
W2 = "Sander, Giryes, Suzuki, Blondel & Peyre 2024, In-Context Autoregressive Learning"
W3 = "Haller & Szwarc 2005, Kaczmarz algorithm in Hilbert space"
W4 = "Kwapien & Mycielski 2001, Kaczmarz algorithm of approximation"
W5 = "Zou, Ren & Liu 2026, Kaczmarz Linear Attention"
W6 = "Tisseur & Meerbergen 2001, The Quadratic Eigenvalue Problem"
W7 = "Kaczmarz 1937, Approximate solution of systems of linear equations"
W8 = "Censor, Eggermont & Gordon 1983, Strong underrelaxation in Kaczmarz"
W9 = "Gohberg, Lancaster & Rodman 2005, Indefinite Linear Algebra"

ROWS = [
    dict(work_id="W1", work=W1, year="2025", venue="ICLR 2025",
         identifier="arXiv:2410.03011v2; DOI 10.48550/arXiv.2410.03011",
         pages_read="pp.1-10 + App. A.1-A.9 (statements)",
         location="Assumption 1-2 p.4; Prop. 2 p.7; Prop. 3 p.7",
         assumptions="x_1 in S^{d-1}; k in {<x,y>, exp(<x,y>)}; f(x)=Wx or Omega x, W,Omega in O(d); hence ||x_t||=1 and k(x_t,x_t)=k(x_1,x_1) constant (stated p.4)",
         stated_conclusion="eta* = 1/k(x1,x1); at eta=1/k(x1,x1), u^n_t=u*_t for n>=t; and x_{t+1}-u*_t = k(x1,x1) mu_t",
         claim="C1", relation_label="direct_corollary", evidence_depth="full-text",
         difference_from_manuscript="P1 gives the 1/kappa step and assumes kappa constant; varying-kappa target shift is outside its assumptions",
         likely_reject_sentence="Normalization is Prop. 2 of Sander & Peyre; Assumption 2 assumes the self-kernel constant"),
    dict(work_id="W1", work=W1, year="2025", venue="ICLR 2025",
         identifier="arXiv:2410.03011v2; DOI 10.48550/arXiv.2410.03011",
         pages_read="pp.1-10 + App. A.1-A.9 (statements)",
         location="p.4 lifting sentence; Thm. 1 p.5; Prop. 5 p.9; App. A.8 pp.17-18",
         assumptions="first-order unit-norm sequences; Euclidean or exp kernel; one-layer two-head causal Transformer",
         stated_conclusion="explicit fixed weights; M_n -> M exponentially in n; M_n=M whenever n>=t (N=id,exp); two heads implement the two sums",
         claim="C2", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="Two heads, one step per layer, depth-t exactness and Q-independent weights are all prior; C2 adds only the G_tau metric",
         likely_reject_sentence="One-layer two-head construction, fixed weights and n>=t are Thm. 1 / Prop. 5 of Sander & Peyre"),
    dict(work_id="W1", work=W1, year="2025", venue="ICLR 2025",
         identifier="arXiv:2410.03011v2; DOI 10.48550/arXiv.2410.03011",
         pages_read="pp.1-10 + App. A.1-A.9 (statements)",
         location="Prop. 4 p.8; proof sketch of Thm. 3 p.8",
         assumptions="k=k_exp linear recursion; P_t = I - nu_t nu_t*",
         stated_conclusion="W_t-W = -W P_1...P_t; p.8: 'without further assumptions, there is no guarantee that (W_t-W)phi(x) converges to 0 for arbitrary x'; p.7 calls W_t -> W 'a stronger result'",
         claim="C3", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="P1 p.7 calls W_t -> W a stronger result and p.8 denies pointwise convergence for arbitrary x; C3 adds an explicit constant on one orbit and a criterion",
         likely_reject_sentence="The authors already note on p.8 that prediction convergence does not imply W_t -> W"),
    dict(work_id="W1", work=W1, year="2025", venue="ICLR 2025",
         identifier="arXiv:2410.03011v2; DOI 10.48550/arXiv.2410.03011",
         pages_read="pp.1-10 + App. A.1-A.9 (statements)",
         location="Thm. 1 last sentence p.5; Prop. 2 p.7",
         assumptions="N=id or N=exp; fixed context length t",
         stated_conclusion="M_n(x_{1:t})=M(x_{1:t}) as long as n>=t; u^n_t=u*_t if n>=t",
         claim="BND", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="Positive form is prior; the negative form is its contrapositive and the binomial error is a computation",
         likely_reject_sentence="'Depth must grow with context' is the last sentence of Thm. 1"),
    dict(work_id="W2", work=W2, year="2024", venue="ICML 2024, PMLR 235:43235-43254",
         identifier="arXiv:2402.05787v2; DOI 10.48550/arXiv.2402.05787",
         pages_read="pp.1-9 + App. A index",
         location="Def. 1 p.4; Assumption 1 p.4; Prop. 3 p.5; Prop. 6 p.6; pair token p.3",
         assumptions="s_{t+1}=W s_t with W in a commuting orthogonal family; one-layer linear multi-head; trained optimum",
         stated_conclusion="H>=d; (B^T A)_{ij}=0 for i!=j (head orthogonality); H=delta heads; Gamma=lambda^2; 2cos(theta)R_theta - I_2 = R_{2theta}",
         claim="C2", relation_label="conditional_extension", evidence_depth="full-text",
         difference_from_manuscript="P2 characterises trained optima under commutativity; C2 constructs explicitly for non-commuting Q but only inside A_1=tau(A_2-I)",
         likely_reject_sentence="2cos(theta)R_theta-I_2=R_{2theta} is the same second-order relation; the pair token is in Sander et al. 2024"),
    dict(work_id="W3", work=W3, year="2005", venue="Studia Mathematica 169(2):123-132",
         identifier="DOI 10.4064/sm169-2-2",
         pages_read="pp.123-132 (10 pp., incl. proofs)",
         location="p.123 unit vectors and eq. (1); p.124 energy identity",
         assumptions="unit vector sequence {e_n}; fixed target x; projections P_n = I - e_n e_n*",
         stated_conclusion="x-x_n = P_n...P_1P_0 x; effective iff products -> 0 strongly; ||x||^2 - lim||x-x_n||^2 = sum|<x,g_n>|^2",
         claim="C1", relation_label="direct_corollary", evidence_depth="full-text",
         difference_from_manuscript="Source normalization is exactly the unit-regressor hypothesis; raw CKD has <e_t,e_t>=kappa_t!=1 and falls outside",
         likely_reject_sentence="Kaczmarz theory requires unit regressors; unnormalized CKD is not the Kaczmarz algorithm"),
    dict(work_id="W3", work=W3, year="2005", venue="Studia Mathematica 169(2):123-132",
         identifier="DOI 10.4064/sm169-2-2",
         pages_read="pp.123-132 (10 pp., incl. proofs)",
         location="Thm. 1 p.126; Thm. 2 pp.129-130; Thm. 3 pp.130-131; Sec. 4 p.131",
         assumptions="unit vectors; linear density; U strictly lower triangular with (I+M)^{-1}=I+U, m_ij=<e_i,e_j>",
         stated_conclusion="effective iff linearly dense and U partial isometry; strongly effective iff U*U=I; stationary case iff spectral measure Lebesgue or singular",
         claim="C3", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="E_t=E_{t-1}P_t is eq. (1) with x=W_g in HS space; budget identity is K-M p.77; criterion is Thm. 1's linear-density side",
         likely_reject_sentence="The whole dichotomy, carrier condition and energy identity are Haller-Szwarc Thm. 1/2"),
    dict(work_id="W3", work=W3, year="2005", venue="Studia Mathematica 169(2):123-132",
         identifier="DOI 10.4064/sm169-2-2",
         pages_read="pp.123-132 (10 pp., incl. proofs)",
         location="Thm. 1 p.126 (n -> infinity only)",
         assumptions="same; no finite-depth notion",
         stated_conclusion="effectivity is an n->infinity limit; no statement about fixed depth",
         claim="BND", relation_label="direct_corollary", evidence_depth="full-text",
         difference_from_manuscript="H-S say nothing about finite depth; BND is elementary nilpotency of I-L",
         likely_reject_sentence="(I-L)^ell is nonzero for ell<T because I-L is strictly lower triangular"),
    dict(work_id="W4", work=W4, year="2001", venue="Studia Mathematica 148(1):75-86",
         identifier="DOI 10.4064/sm148-1-7 (erratum DOI 10.4064/sm176-1-7, 2006 p.93)",
         pages_read="pp.75-86 (12 pp., incl. proofs) + erratum p.93",
         location="p.75 and p.77 normalization f_k(e_k)=1; eq. (1.0) p.77; Prop. 1 p.79; Thm. 2 p.81; Rem. 2 p.83",
         assumptions="f_k(e_k)=1; Hilbert case ||e_k||=1; fixed target; stationary sequences for Thm. 2",
         stated_conclusion="energy identity p.77; i.i.d. random projections give strong convergence a.s.; stationary linearly dense unit sequences effective iff spectral measure Lebesgue or singular",
         claim="C3", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="The 'budget identity' is this p.77 energy identity with x=W_g; only the computed lambda is specific",
         likely_reject_sentence="The budget identity is the Parseval identity of Kwapien-Mycielski p.77"),
    dict(work_id="W4", work=W4, year="2001", venue="Studia Mathematica 148(1):75-86",
         identifier="DOI 10.4064/sm148-1-7",
         pages_read="pp.75-86 (12 pp., incl. proofs) + erratum p.93",
         location="p.75 and p.77 f_k(e_k)=1; p.77 ||e_k||=1",
         assumptions="normalization f_k(e_k)=1 assumed throughout",
         stated_conclusion="normalized Kaczmarz only; unnormalized recursion outside the framework",
         claim="C1", relation_label="direct_corollary", evidence_depth="full-text",
         difference_from_manuscript="Same as W3: source normalization restores the standing hypothesis",
         likely_reject_sentence="K-M assume f_k(e_k)=1 from p.75/p.77"),
    dict(work_id="W5", work=W5, year="2026", venue="arXiv preprint",
         identifier="arXiv:2605.08587v1; DOI 10.48550/arXiv.2605.08587",
         pages_read="pp.1-6 + App. A structure",
         location="eqs. (2)-(3) p.3; Prop. 1 p.3; Thm. 1 p.4; Prop. 2 p.4",
         assumptions="state S_t in R^{d_k x d_v}; per-token constraint S^T k_t = v_t; rank-one delta-rule write",
         stated_conclusion="beta_t = eta_t/(||k_t||^2+eps) is an orthogonal projection, exact line-search minimiser, and normalized SGD",
         claim="C1", relation_label="known", evidence_depth="full-text",
         difference_from_manuscript="Key-norm normalization is prior; P4's constraint target is not rescaled, so no target-mismatch object exists there",
         likely_reject_sentence="Self-normalized Kaczmarz is Thm. 1 of Zou et al. 2026"),
    dict(work_id="W6", work=W6, year="2001", venue="SIAM Review 43(2):235-286",
         identifier="DOI 10.1137/S0036144500381988",
         pages_read="52 pp. (journal layout); Secs. 1, 3.4, 3.10, 5.3",
         location="Sec. 3.4 pp.252-253 companion linearization; Sec. 3.10.2 p.263 structure-preserving linearization",
         assumptions="quadratic matrix polynomial; linearization by a 2n x 2n pencil",
         stated_conclusion="companion linearizations L1-L4 are standard; structured QEPs admit structure-preserving linearizations",
         claim="C2", relation_label="direct_corollary", evidence_depth="full-text",
         difference_from_manuscript="Companion isometry is classical G-orthogonal algebra; the G_tau characterisation is a three-line block computation",
         likely_reject_sentence="The companion isometry is a textbook G-orthogonal matrix"),
    dict(work_id="W7", work=W7, year="1937", venue="Bull. Acad. Polon. Sci. Lett. A 35:355-357; Engl. transl. Int. J. Control 57(6):1269-1271",
         identifier="DOI 10.1080/00207179308934446 (translation)",
         pages_read="none (paywalled)", location="n/a",
         assumptions="NOT REVIEWED (known only from Haller-Szwarc p.123 and Kwapien-Mycielski p.75)",
         stated_conclusion="secondary report: finite dimension + periodic + linearly dense => effective",
         claim="C3", relation_label="unverified", evidence_depth="not-reviewed",
         difference_from_manuscript="1937 is the positive periodic case; C3 is the non-linearly-dense failure case",
         likely_reject_sentence="Cannot be used until read; secondary report only"),
    dict(work_id="W8", work=W8, year="1983", venue="Numerische Mathematik 41(1):83-92",
         identifier="DOI 10.1007/BF01396307",
         pages_read="none (paywalled; no abstract)",
         location="n/a", assumptions="NOT REVIEWED",
         stated_conclusion="unverified lead: for inconsistent systems the relaxed Kaczmarz limit is a weighted least-squares solution depending on row scaling",
         claim="C1", relation_label="unverified", evidence_depth="not-reviewed",
         difference_from_manuscript="If confirmed, C1 moves from direct_corollary to known",
         likely_reject_sentence="Row scaling changing the Kaczmarz limit is classical (Censor et al. 1983)"),
    dict(work_id="W9", work=W9, year="2005", venue="Birkhauser (book)",
         identifier="DOI 10.1007/b137517; ISBN 978-3-7643-7349-8",
         pages_read="none (book)", location="n/a", assumptions="NOT REVIEWED",
         stated_conclusion="unverified background: G-unitary matrices, indefinite inner products",
         claim="C2", relation_label="unverified", evidence_depth="not-reviewed",
         difference_from_manuscript="If the book states the G_tau companion characterisation, C2 moves to known",
         likely_reject_sentence="Standard indefinite linear algebra"),
]


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PRIOR_ART_MATRIX.csv")
    for r in ROWS:
        if r["evidence_depth"] == "not-reviewed" and r["relation_label"] != "unverified":
            sys.exit("not-reviewed rows must be labelled unverified: " + r["work_id"])
        if r["relation_label"] not in {
            "known", "direct_corollary", "conditional_extension",
            "potential_increment", "unverified",
        }:
            sys.exit("bad label: " + r["relation_label"])
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r in ROWS:
            w.writerow(r)
    print("wrote", out, len(ROWS), "rows")


if __name__ == "__main__":
    main()
