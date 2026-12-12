"""Visible CKD certificates under the fixed shared G_tau family.

Only observed states, tau, known bounds, and predeclared delta/ridge enter.
Float64 evaluations of exact real formulas, not outward-rounded enclosures.
True Q/B or innovations are not accepted by the public certificate interface.
"""
from pathlib import Path
import sys
import numpy as np

SOURCE=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(SOURCE/'continuation_02'/'scripts'))
from terminal_certificate import observable_terminal_certificate, terminal_label_weights
import ckd_reference as ckd


def _validate_delta(delta):
    if not np.isfinite(delta) or not 0<float(delta)<1:
        raise ValueError('delta must be finite and strictly between zero and one')


def optimize_scaled_anchor(weights,anchor,bounds,radius):
    theta,a,b=map(lambda x:np.asarray(x,dtype=float),(weights,anchor,bounds))
    if (theta.ndim!=1 or a.shape!=theta.shape or b.shape!=theta.shape
            or not all(np.isfinite(x).all() for x in (theta,a,b))
            or np.any(b<0) or not np.isfinite(radius) or radius<0):
        raise ValueError('finite matching vectors, nonnegative bounds/radius required')
    active=(a!=0)&(b>0)
    with np.errstate(over='ignore',divide='ignore',invalid='ignore'):
        ratios=theta[active]/a[active]
    if not np.isfinite(ratios).all():
        raise ArithmeticError('nonfinite scale breakpoint')
    choices=np.unique(np.r_[0.,ratios])
    residuals=np.abs(theta[None,:]-choices[:,None]*a[None,:])@b
    objectives=np.abs(choices)*radius+residuals
    i=int(np.argmin(objectives));c=float(choices[i])
    return {'bound':float(objectives[i]),'scale':c,'residual':float(residuals[i]),
            'scaled_radius':abs(c)*float(radius),'candidate_count':len(choices)}


def regression_confidence(inputs,outputs,query,sigma,delta=.05,ridge=1.):
    x,y,a=map(lambda v:np.asarray(v,dtype=float),(inputs,outputs,query))
    _validate_delta(delta)
    if (x.ndim!=2 or y.shape!=x.shape or a.shape!=(x.shape[1],)
            or not all(np.isfinite(v).all() for v in (x,y,a))
            or not np.isfinite(sigma) or sigma<0 or not np.isfinite(ridge) or ridge<=0):
        raise ValueError('finite d-dimensional regression pairs, sigma>=0, ridge>0 required')
    d=len(a);s=ridge*np.eye(d)+x.T@x
    invquery=np.linalg.solve(s,a)
    qhat=np.linalg.solve(s,(y.T@x).T).T
    sign,logdet=np.linalg.slogdet(s/ridge)
    if sign<=0:raise ArithmeticError('positive definite ridge matrix required')
    chi=float(np.sqrt(d*logdet+2*np.log(1/delta)))
    leverage=float(a@invquery)
    noise=float(sigma*chi*np.sqrt(max(0.,leverage)))
    bias=float(ridge*np.linalg.norm(invquery))
    return {'Qhat':qhat,'S':s,'mean':qhat@a,'chi':chi,'logdet':float(logdet),
            'leverage':leverage,'noise_radius':noise,'ridge_radius':bias,
            'radius':noise+bias,'design_min_eigenvalue':float(np.linalg.eigvalsh(x.T@x)[0])}


def procrustes_candidate(inputs,outputs):
    x,y=map(lambda v:np.asarray(v,dtype=float),(inputs,outputs))
    if x.ndim!=2 or x.shape!=y.shape or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('finite matching regression arrays required')
    if len(x)==0:return np.eye(x.shape[1])
    left,_,right=np.linalg.svd(y.T@x,full_matrices=True)
    return left@right


def metric_for(d,tau):
    if not np.isfinite(tau) or abs(tau)>=1:raise ValueError('|tau|<1 required')
    i=np.eye(d)
    return np.block([[i,tau*i],[tau*i,i]])


def normalized_weight_lipschitz(distances,anchor_norm):
    distances=np.asarray(distances,dtype=float)
    if distances.ndim!=1 or len(distances)<1 or np.any(distances<0) or not np.isfinite(distances).all():
        raise ValueError('finite nonnegative prefix distances required')
    if len(distances)==1:return 0.
    eta=np.minimum(1.,(distances[:,None]+distances[None,:])/np.sqrt(np.e))
    dg=np.linalg.norm(eta[-1,:-1]);dt=np.linalg.norm(np.tril(eta[:-1,:-1],-1))
    return float(min(2.,distances[-1]+np.sqrt(2.)*np.sum(distances[:-1]),2*(dg+dt*anchor_norm)))


def fitted_transfer_certificate(states,tau,bounds,delta=.05,weights=None):
    _validate_delta(delta)
    z=np.asarray(states,dtype=float);b=np.asarray(bounds,dtype=float)
    d=z.shape[1]//2;g=metric_for(d,tau)
    if b.shape!=(len(z)-1,) or np.any(b<0):raise ValueError('one bound per historical label required')
    theta=terminal_label_weights(ckd.prepare_weights(z,g,np.float64)) if weights is None else np.asarray(weights,dtype=float)
    x=z[:,:d];previous=z[:,d:];r=previous+tau*x;u=x[1:]+tau*x[:-1]
    fitted=procrustes_candidate(r[:-1],u)
    candidate=[z[0].copy()]
    for _ in range(len(z)-1):
        last=candidate[-1];current=last[:d];prev=last[d:]
        nxt=tau*(fitted-np.eye(d))@current+fitted@prev
        candidate.append(np.r_[nxt,current])
    candidate=np.asarray(candidate)
    anchor=terminal_label_weights(ckd.prepare_weights(candidate,g,np.float64))
    difference=z-candidate
    distances=np.sqrt(np.maximum(0.,np.einsum('ti,ij,tj->t',difference,g,difference)))
    radius0=float(np.sqrt(z[0]@g@z[0]));budgets=np.r_[0.,np.cumsum(b)]
    comparison=np.minimum(2*radius0,distances+budgets)
    ell=normalized_weight_lipschitz(comparison,np.linalg.norm(anchor))
    q=float(np.sqrt(2*np.log(2/delta)))
    nominal=float(q*np.linalg.norm(b*anchor))
    transfer=float((q*np.max(b,initial=0.)+np.linalg.norm(b))*ell)
    opt=optimize_scaled_anchor(theta,anchor,b,nominal+transfer)
    eta=float(np.linalg.norm(u-r[:-1]@fitted.T))
    return {'noise_bound':opt['bound'],'scale':opt['scale'],
            'probability_term':abs(opt['scale'])*nominal,
            'transfer_term':abs(opt['scale'])*transfer,'residual_term':opt['residual'],
            'unscaled_nominal':nominal,'unscaled_transfer':transfer,'ell':ell,
            'fit_residual':eta,'distance_max':float(np.max(distances)),
            'distance_last':float(distances[-1]),'anchor':anchor,'fitted_R':fitted,
            'baseline':float(np.abs(theta)@b),'candidate_states':candidate,
            'candidate_count':opt['candidate_count']}


def past_window_certificate(states,tau,bounds,delta=.05,weights=None):
    _validate_delta(delta)
    z=np.asarray(states,dtype=float);b=np.asarray(bounds,dtype=float)
    h=len(z);n=h-1;m=n//2;r=h-m;g=metric_for(z.shape[1]//2,tau)
    theta=terminal_label_weights(ckd.prepare_weights(z,g,np.float64)) if weights is None else np.asarray(weights,dtype=float)
    if b.shape!=(n,) or np.any(b<0):raise ValueError('one bound per past label required')
    baseline=float(np.abs(theta)@b)
    if m==0:
        return {'noise_bound':baseline,'baseline':baseline,'anchor':np.empty(0),
                'radius':0.,'probability_term':0.,'residual_term':0.,'head_term':baseline,
                'scale':0.,'m':m,'r':r,'candidate_count':1}
    earlier=z[r-m-1:r]
    anchor=terminal_label_weights(ckd.prepare_weights(earlier,g,np.float64))
    tail=theta[r-1:];btail=b[r-1:]
    radius=float(np.sqrt(2*np.log(2/delta))*np.linalg.norm(btail*anchor))
    head=float(np.abs(theta[:r-1])@b[:r-1])
    opt=optimize_scaled_anchor(tail,anchor,btail,radius)
    return {'noise_bound':head+opt['bound'],'baseline':baseline,'anchor':anchor,
            'radius':radius,'probability_term':opt['scaled_radius'],
            'residual_term':opt['residual'],'head_term':head,'scale':opt['scale'],
            'm':m,'r':r,'candidate_count':opt['candidate_count']}


def visible_certificate_bundle(states,tau,bounds,delta=.05,ridge=1.):
    z=np.asarray(states,dtype=float);b=np.asarray(bounds,dtype=float)
    if z.ndim!=2 or len(z)<1 or z.shape[1]%2 or not np.isfinite(z).all():
        raise ValueError('finite nonempty paired states required')
    d=z.shape[1]//2;g=metric_for(d,tau)
    old=observable_terminal_certificate(z,g,tau,b)
    theta=old['vartheta'];x=z[:,:d];previous=z[:,d:]
    prediction=theta@x[1:]
    r=previous+tau*x;u=x[1:]+tau*x[:-1]
    reg=regression_confidence(r[:-1],u,r[-1],float(np.max(b,initial=0.)),delta,ridge)
    center=float(np.linalg.norm(reg['mean']-tau*x[-1]-prediction))
    lo=max(0.,center-reg['radius']);up=center+reg['radius']
    fitted=fitted_transfer_certificate(z,tau,b,delta,theta)
    window=past_window_certificate(z,tau,b,delta,theta)
    out={'H':len(z),'prediction':prediction,'theta':theta,
         'baseline_noise':old['noise_l1_envelope'],'baseline_total':old['geometric_certificate'],
         'geometric_bias':old['geometric_bias_bound'],'physical_center':center,
         'physical_radius':reg['radius'],'physical_lower':lo,'physical_upper':up,
         'physical_upper_capped':min(up,old['geometric_certificate']),
         'ridge_noise_radius':reg['noise_radius'],'ridge_bias_radius':reg['ridge_radius'],
         'ridge_chi':reg['chi'],'ridge_logdet':reg['logdet'],'query_leverage':reg['leverage'],
         'design_min_eigenvalue':reg['design_min_eigenvalue'],'Qhat':reg['Qhat'],
         'transfer_noise':fitted['noise_bound'],'window_noise':window['noise_bound'],
         'transfer_total':old['geometric_bias_bound']+fitted['noise_bound'],
         'window_total':old['geometric_bias_bound']+window['noise_bound'],
         'fitted_anchor':fitted['anchor'],'fitted_R':fitted['fitted_R'],
         'window_anchor':window['anchor']}
    for prefix,item in [('transfer',fitted),('window',window)]:
        for k,v in item.items():
            if np.isscalar(v):out[prefix+'_'+k]=v
    return out
