"""Oracle-only diagnostics; HS norms are computed independently from kernel coefficients."""
import numpy as np
from process_fixture import matvec

def trajectory_metrics(system,xs,innovations,predictions):
    h=len(innovations)
    z=np.asarray([xs[t]+xs[t-1] for t in range(1,h+1)],dtype=float)
    g=np.asarray(system["G"],dtype=float)
    mu=np.asarray([tuple(a+b for a,b in zip(matvec(system["A1"],xs[t]),matvec(system["A2"],xs[t-1])))
                   for t in range(1,h+1)],dtype=float)
    y=np.asarray(xs[2:],dtype=float); noise=np.asarray(innovations,dtype=float)
    e=mu-np.asarray(predictions,dtype=float)
    r=y-np.asarray(predictions,dtype=float)
    state_energy=np.einsum("ti,ij,tj->t",z,g,z)
    kappa=np.exp(state_energy)
    esq=np.einsum("ti,ti->t",e,e); rsq=np.einsum("ti,ti->t",r,r)
    nsq=np.einsum("ti,ti->t",noise,noise)
    cross=2*np.einsum("ti,ti->t",e,noise)
    dif=z[:,None,:]-z[None,:,:]
    gamma=np.exp(-.5*np.einsum("tsi,ij,tsj->ts",dif,g,dif))
    alpha=r/np.sqrt(kappa)[:,None]
    a0=float(system["a0"]); direct=[a0]
    normw=0.; target_cross=0.
    for t in range(h):
        prior=gamma[t,:t]@alpha[:t]
        normw+=2*float(np.dot(alpha[t],prior))+float(np.dot(alpha[t],alpha[t]))
        target_cross+=float(np.dot(alpha[t],mu[t]))/np.sqrt(kappa[t])
        direct.append(a0-2*target_cross+normw)
    direct=np.asarray(direct)
    ell=esq/kappa; qnoise=nsq/kappa
    s=np.cumsum(qnoise)
    strict_slack=a0+(s[-2] if h>1 else 0.)-float(np.sum(ell))
    suffix=np.maximum.accumulate(kappa[::-1])[::-1]
    suffix_bound=a0*suffix[0]+sum(suffix[t+1]*qnoise[t] for t in range(h-1))
    return {"state_energy":state_energy,"kappa":kappa,"clean_sq":esq,"observed_sq":rsq,
            "noise_sq":nsq,"cross":cross,"normalized_clean_sq":ell,"normalized_noise_sq":qnoise,
            "hs_error_sq":direct,"energy_defect":np.diff(direct)+ell-qnoise,
            "strict_past_slack":strict_slack,"suffix_physical_bound":float(suffix_bound),
            "observation_identity_defect":rsq-esq-nsq-cross,
            "zero_predictor_sq":np.einsum("ti,ti->t",mu,mu)}
