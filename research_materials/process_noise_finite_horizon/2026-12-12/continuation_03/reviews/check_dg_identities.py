"""Non-author deterministic checks of D2. No newly sampled trajectories."""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve_triangular

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1]
sys.path.insert(0, str(SOURCE / 'scripts'))
import process_fixture as fixture


def weights(z, g):
    h = np.einsum('ti,ij,tj->t', z, g, z)
    delta = z[:, None, :] - z[None, :, :]
    gram = np.exp(-np.einsum('tsi,ij,tsj->ts', delta, g, delta) / 2)
    w = solve_triangular(np.tril(gram[:-1, :-1]).T, gram[:-1, -1], lower=False)
    theta = np.exp((h[-1] - h[:-1]) / 2) * w
    return theta, w, gram


def reconstruct(stream, b, system):
    eps = [tuple(b * sign if j == coord else F(0) for j in range(2))
           for coord, sign in stream]
    xs = fixture.simulate_process(system['A1'], system['A2'], system['x0'], system['x1'], eps)
    return xs, eps


def main():
    # Exact declared two-point law: the only fresh numbers evaluate its formula.
    a, b = 0.7, 0.03
    noise = np.array([-b * np.exp(-a*b), b * np.exp(a*b)])
    expected_mean = b * np.sinh(a*b)
    expected_variance = b*b*np.cosh(a*b)**2
    assert abs(noise.mean() - expected_mean) < 1e-16
    assert abs(noise.var() - expected_variance) < 1e-16
    assert expected_mean > 0

    # Check DG.14 in an actual nonparallel two-dimensional subspace.
    nu, mu = np.array([1., 0.]), np.array([0.6, 0.8])
    pn, pm = np.eye(2)-np.outer(nu, nu), np.eye(2)-np.outer(mu, mu)
    diff = np.vstack((pn-pm, nu-mu))
    j_square = float(np.linalg.norm(diff, 2)**2)
    j_expected = (1-0.6)*(3+0.6)
    assert abs(j_square-j_expected) < 1e-14

    pilot = SOURCE / 'results' / 'pilot'
    streams = json.loads((pilot / 'innovation_streams.json').read_text())
    saved = {(r['b'], r['seed']): r['exact_state_sha256'] for r in
             map(json.loads, (pilot/'trajectory_hashes.jsonl').read_text().splitlines())}
    system = fixture.system()
    g = np.asarray(system['G'], float)
    xs0, _ = reconstruct(streams['0'], F(0), system)
    z0full = np.asarray([xs0[t]+xs0[t-1] for t in range(1,129)], float)
    records = []
    for bstr, seed, h in [('0.01',0,32), ('0.05',127,128)]:
        xs, eps = reconstruct(streams[str(seed)], F(bstr), system)
        digest = fixture.exact_state_hash(xs)
        assert digest == saved[(bstr, seed)]
        z = np.asarray([xs[t]+xs[t-1] for t in range(1,h+1)], float)
        z0 = z0full[:h]
        theta,w,gram = weights(z,g)
        theta0,w0,gram0 = weights(z0,g)
        e = np.sqrt(np.einsum('ti,ij,tj->t',z-z0,g,z-z0))
        eta = np.minimum(1,(e[:,None]+e[None,:])/np.sqrt(np.e))
        dg = np.linalg.norm(eta[:-1,-1])
        dt = np.linalg.norm(np.tril(eta[:-1,:-1],-1))
        weight_bound = min(2.,e[-1]+np.sqrt(2)*np.sum(e[:-1]),2*(dg+dt*np.linalg.norm(w0)))
        weight_gap = np.linalg.norm(w-w0)
        assert np.linalg.norm(w) <= 1+1e-13
        assert np.linalg.norm(w0) <= 1+1e-13
        assert np.linalg.norm(theta0-w0) < 1e-13
        assert weight_gap <= weight_bound+1e-13
        assert np.max(np.abs(gram-gram0)-eta) <= 1e-13
        r0 = 1.
        amps = np.full(h-1,float(F(bstr)))
        aa = np.max(r0*(e[-1]+e[:-1])+(e[-1]**2+e[:-1]**2)/2)
        geom_rem = np.linalg.norm(amps)*(np.exp(aa)*weight_bound+np.expm1(aa)*np.linalg.norm(theta0))
        exact_rem = np.abs(theta-theta0)@amps
        eps_float = np.asarray(eps[:h-1],float)
        actual_gap = np.linalg.norm((theta-theta0)@eps_float)
        assert actual_gap <= exact_rem+1e-13
        assert exact_rem <= geom_rem+1e-13
        records.append({'b':bstr,'seed':seed,'H':h,'trajectory_hash_matches':True,
                        'weight_l2':float(np.linalg.norm(w)),
                        'reference_l2':float(np.linalg.norm(w0)),
                        'weight_gap':float(weight_gap),'weight_bound':float(weight_bound),
                        'actual_noise_difference':float(actual_gap),
                        'exact_remainder':float(exact_rem),'geometric_remainder':float(geom_rem)})
    result={'status':'PASS','new_random_samples':0,'D2_two_point_mean':float(expected_mean),
            'D2_two_point_variance':float(expected_variance),'DG14_squared_norm':j_square,
            'DG14_expected':j_expected,'frozen_cases':records}
    (HERE/'dg_identity_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
