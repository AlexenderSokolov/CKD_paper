"""Independent 100-digit reconstruction from the exact binary inputs saved with each prompt."""
from decimal import Decimal as D, localcontext

import numpy as np


def dec(array):
    return np.vectorize(lambda x: D.from_float(float(x)), otypes=[object])(array)


def exact_gap(array, exact):
    return float(np.max(np.abs(dec(array)-exact)))


def decimal_layers(p, g, y, eta, method, n_layers):
    with localcontext() as context:
        context.prec = 100
        p, g, y = dec(p), dec(g), dec(y)
        eta = D.from_float(eta)
        logk = (p @ g) @ p.T
        weights = []
        fixed = []
        for i in range(len(y)):
            a = [(logk[i,j]-logk[j,j]).exp() for j in range(i+1)]
            if method == 'row_source':
                total = sum(a)
                a = [z/total for z in a]
            a = np.array(a, dtype=object)
            weights.append(a)
            if i:
                fixed.append((a[:-1] @ (y[:i]-np.asarray(fixed))) / a[-1])
            else:
                fixed.append(np.array([D(0)]*y.shape[1], dtype=object))
        fixed = np.asarray(fixed)
        v = np.full_like(y, D(0))
        for ell in range(n_layers+1):
            yield ell, v, fixed
            if ell == n_layers:
                break
            if method == 'source' and eta == 1 and ell >= len(v)-1:
                # For unit diagonal the update written strictly causally has settled exactly.
                continue
            residue = y-v
            v = np.asarray([
                (1-eta*a[-1])*v[i] + eta*(a[:-1] @ residue[:i])
                if i else (1-eta*a[-1])*v[i]
                for i,a in enumerate(weights)])
