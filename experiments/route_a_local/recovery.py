"""Frozen-query and replay interventions for scalar noiseless AR(2)."""
import numpy as np


def trajectory(operator, x0, x1, n):
    states = [x0, x1]
    for _ in range(n + 1):
        states.append(operator[0]*states[-1] + operator[1]*states[-2])
    return np.array(states)


def update(w, p, y):
    residual = y - w @ p
    return w + (residual / (p @ p)) * p


def replay_indices(n, k):
    early = np.arange(k) % 2
    return {"early_alternating": early, "late_alternating": n-2+early,
            "early_blocked": np.repeat([0,1], k//2)}


def run_recovery(arrays):
    cases = {"persistent": ([1.,-1.], .3, 1.), "rank_one": ([1.2,-.2],1.,1.)}
    for rho in [.05,.2,.5,.8,.95]:
        for a in [.1,.3,.7,.9]:
            cases[f"decay_{rho:g}_{a:g}"] = ([1+rho,-rho],a,1.)
    directions = 2*np.pi*np.arange(64)/64
    circle = np.column_stack([np.cos(directions),np.sin(directions)])
    arrays["unit_circle"] = circle
    rows = []
    for key, (coeff,x0,x1) in cases.items():
        target = np.array(coeff)
        x = trajectory(target, x0, x1, 399)
        p = np.column_stack([x[1:-1],x[:-2]])
        y = x[2:]
        w = np.zeros(2)
        ledger = 0.
        history = []
        arrays[key+"_states"] = x
        for i, (feature, label) in enumerate(zip(p[:399],y[:399])):
            online = label-w@feature
            w = update(w, feature, label)
            ledger += online**2/(feature@feature)
            book_gap = abs(ledger + np.linalg.norm(target-w)**2 - target@target)
            assert book_gap < 1e-9
            history.append([online,*w,book_gap])
            n = i+1
            if n not in (2,4,8,16,32,64,120,256,399):
                continue
            ols, _, rank, singular = np.linalg.lstsq(p[:n],y[:n],rcond=None)
            estimators = {"single": w.copy(), "ols": ols}
            for passes in [2,8,32]:
                # Linear-affine fold of one chronological replay pass.
                transform = np.eye(2)
                bias = np.zeros(2)
                for point, value in zip(p[:n],y[:n]):
                    projection = np.eye(2)-np.outer(point,point)/(point@point)
                    transform = projection @ transform
                    bias = update(bias,point,value)
                np.testing.assert_allclose(bias,w,rtol=1e-12,atol=1e-12)
                repeated = w.copy()
                for _ in range(passes-1):
                    repeated = transform @ repeated + bias
                estimators[f"replay_{passes}_passes"] = repeated
            if n in (64,399):
                for k in (2,8,32):
                    for arm, ids in replay_indices(n,k).items():
                        copy = w.copy()
                        for j in ids:
                            copy = update(copy,p[j],y[j])
                        estimators[f"{arm}_{k}"] = copy
            for method, estimate in estimators.items():
                error = target-estimate
                queries = circle @ error
                circle_gap = abs(np.mean(queries**2) - (error@error)/2)
                assert circle_gap < 1e-11
                rows.append(dict(case=key,n=n,method=method,estimate=estimate.tolist(),
                                 rank=int(rank),singular=singular.tolist(),
                                 operator=float(np.linalg.norm(error)),circle_gap=float(circle_gap),
                                 single_preupdate_residual=float(online),next_error=float(y[n]-p[n]@estimate),
                                 early_query=float(p[0]@error),circle_mse=float(np.mean(queries**2))))
                arrays[f"{key}_{n}_{method}_signed_queries"] = queries
        arrays[key+"_online_history"] = np.array(history)
    return rows
