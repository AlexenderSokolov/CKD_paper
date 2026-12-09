# A fully classified zero-DC nonconvolution example

Take the real scalar recurrence x_{t+1}=−x_{t−1}, x_0=0,x_1=1, with invertible orthogonal companion, and set G=(log 2) diag(1,2) in the adjacent-state coordinates. The four successive states are (1,0),(0,1),(−1,0),(0,−1) and the actual labels are 0,−1,0,1. The unnormalized causal edge weights q_{t+1,t} alternate 1/2,1/4, so they do not depend on lag alone.

The exact q matrix and numerical interval certificates are recorded in `period_four_certificate.json`. With s=u², 0<u<1, the matrix B(s) of the main periodic paper has two by two block form [[A,sC],[C,A]], by half-cycle symmetry. Therefore its positive left Perron row is a positive normalization of [v,u v], where v is the positive left row of

    A+u C = [[s+u/4, (s+u)/4], [(1+u)/2, s+u/16]].

Its physical projection on the label array is −(1−u)v_2 times the same normalization. In particular it is nonzero at every interior saddle and has a first-order zero at u=1. Equations (3),(4) of the periodic theorem give failure at every logarithmic and sublinear-power path, failure at every 0<c<c_* on the linear paths, and success for every c≥c_*, including equality. The last positive fixed-layer and the zero-layer boundary retain the actual zero labels on some phases.

For a direct rational enclosure put b=(a+d+sqrt((a−d)^2+4UD))/2 for the displayed matrix with diagonal a,d and upper and lower entries U,D. At fixed rational u evaluate m(u²)=u (db/du)/(2b)+u²/(1−u²), c=1/(4m), and Λ=c log(b/(1−u²))−(log(u²))/4. At u=0.13162 these enclosures have c in (0.60435558,0.60435560), Λ<−0.00002286. At u=0.13164 they have c in (0.60431998,0.60432000), Λ>0.00003684. The proved unique zero therefore lies in (0.604,0.605). The script rounds square roots outward on a rational grid and encloses logs by the positive atanh series after dyadic reduction to [1,2]. It additionally checks the original signed triangular layer recurrence through a prefix of 15 and its nilpotent tail; that finite check is separate from the all-integer analytic theorem.
