"""Floating comparison of the differentiated Volterra and actual causal fixed points."""

import json
import math

import numpy as np
from numpy.polynomial.legendre import leggauss

from bp3_near_fourth_resonance import root_for
from bp3_terminal_fourier_operator import report
from bp3_volterra_detuning_limit import evaluation_rows, kernel_operator


DETUNINGS = (0.5, 1.0, math.pi/2)
ORDERS = (24, 48, 96)
SCALES = (64, 256, 1024, 2048)
DEPTHS = (64, 256, 1024, 4096)
PHASES = np.arange(4)*np.pi/2


def kernel(query, sources):
    xx,yy = np.cos(sources),np.sin(sources)
    x,y = np.cos(query)[:,None,None],np.sin(query)[:,None,None]
    return np.exp(2*xx[None,:,:]*(x-xx[None,:,:])+yy[None,:,:]*(y-yy[None,:,:]))


def stationary_profile(detuning, order):
    u = (1-np.cos(np.pi*np.arange(order+1)/order))/2
    quadrature,weight = leggauss(2*order)
    quadrature,weight = (quadrature+1)/2,weight/2
    count = len(u)
    matrix = np.empty((4,count,4,count))
    # Qf=g is equivalent to M(u)f(u) + integral(partial_u q*f)=4g'(u).
    for index,position in enumerate(u):
        v = position*quadrature
        query = PHASES-detuning*position
        source = PHASES[:,None]-detuning*v[None,:]
        dq_factor = detuning*(2*np.sin(query)[:,None,None]*np.cos(source)[None,:,:]
                              -np.cos(query)[:,None,None]*np.sin(source)[None,:,:])
        dq = kernel(query,source)*dq_factor*weight[None,None,:]
        matrix[:,index,:,:] = position*(dq @ evaluation_rows(u,v))
        matrix[:,index,:,index] += kernel(query,query[:,None])[:,:,0]
    target = 4*np.tile(np.exp(-4j*detuning*u),4)
    solution = np.linalg.solve(matrix.reshape((4*count,4*count)),
                               np.column_stack((target.real,target.imag)))
    return u,(solution[:,0]+1j*solution[:,1]).reshape((4,count))


def actual_path(detuning, size):
    # Each row belongs to one exact rational unit-circle root, represented
    # here in floating arithmetic. Using beta avoids a long-angle phase subtraction.
    parameter = max(2,round(size/detuning)) if detuning else 1
    real,imag,denominator = root_for(parameter)
    beta = math.atan2(real,imag)
    indices = np.arange(size)
    theta = PHASES[indices%4]-indices*beta
    states = np.column_stack((np.cos(theta)+math.tan(beta)*np.sin(theta),
                              np.sin(theta)/math.cos(beta)))
    if beta==0:
        forcing = indices.astype(complex)
    else:
        forcing = np.expm1(-4j*beta*indices)/np.expm1(-4j*beta)
    result = np.empty(size,dtype=complex)
    for index,state in enumerate(states):
        past = states[:index]
        q = np.exp(2*past[:,0]*(state[0]-past[:,0])+past[:,1]*(state[1]-past[:,1]))
        result[index] = forcing[index]-q@result[:index]
    return result,{"size":size,"A1":f"{2*real}/{denominator}","scaled_angle_gap":size*beta}


def terminal_comparison(detuning, grid, profile, scales):
    results = []
    for size in scales:
        actual,summary = actual_path(detuning,size)
        indices = np.arange(size//2,size)
        interpolated = evaluation_rows(grid,indices/size) @ profile.T
        matched = interpolated[np.arange(len(indices)),indices%4]
        summary["latter_half_disagreement"] = float(np.max(abs(actual[indices]-matched)))
        summary["terminal_endpoint_disagreement"] = float(np.max(abs(actual[-4:]-profile[:,-1])))
        summary["terminal_magnitudes"] = np.abs(actual[-4:]).tolist()
        results.append(summary)
    return results


def long_depth_comparison(detuning,order,profile,depths):
    operator,force = kernel_operator(detuning,order)
    vector = profile.ravel()
    residual = float(np.max(abs(operator@vector-force)))
    transient = np.column_stack((vector.real,vector.imag))
    results = []
    targets = set(depths)
    for j in range(1,max(depths)+1):
        transient -= operator@transient
        if j in targets:
            profile_error = np.hypot(transient[:,0],transient[:,1]).reshape(profile.shape)
            results.append({"depth":j,"terminal_transient":profile_error[:,-1].tolist(),
                            "whole_transient":float(profile_error.max())})
    return residual,results


def main(detunings=DETUNINGS,orders=ORDERS,scales=SCALES,depths=DEPTHS):
    report(plan=[{"phase":"stationary-detunings","of":len(detunings),"unit":"scaled detunings"}])
    for index,c in enumerate(detunings,1):
        profiles = [stationary_profile(c,order) for order in orders]
        discrepancies = [float(np.max(abs(fa-(evaluation_rows(ub,ua)@fb.T).T)))
                         for (ua,fa),(ub,fb) in zip(profiles,profiles[1:])]
        grid,profile = profiles[-1]
        assert np.max(abs(profile[:2]-profile[2:]))<1e-8
        residual,transients = long_depth_comparison(c,orders[-1],profile,depths)
        print(json.dumps({"detuning":c,"orders":orders,"whole_mesh_disagreement":discrepancies,
                          "first_kind_residual":residual,"endpoint_magnitudes":abs(profile[:,-1]).tolist(),
                          "transients":transients,"actual_paths":terminal_comparison(c,grid,profile,scales)},
                         allow_nan=False),flush=True)
        report(phase="stationary-detunings",step=index,of=len(detunings),unit="scaled detunings",
               m={"detunings_completed":index})


if __name__=="__main__":
    main()
