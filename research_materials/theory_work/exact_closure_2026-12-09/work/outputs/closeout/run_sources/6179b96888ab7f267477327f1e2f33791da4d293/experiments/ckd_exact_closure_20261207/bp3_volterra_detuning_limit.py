"""Floating-point diagnostics for the four-phase Volterra detuning limit."""

import json
import math

import numpy as np
from numpy.polynomial.legendre import leggauss

from bp3_terminal_fourier_operator import report


DETUNINGS = (0.0,0.25,0.5,0.75,1.0,math.pi/2)
ORDERS = (24,48,96)


def evaluation_rows(nodes, samples):
    """Barycentric interpolation on ascending Chebyshev-Lobatto nodes."""
    weights = (-1.0)**np.arange(len(nodes))
    weights[[0,-1]] *= 0.5
    differences = samples[:,None]-nodes[None,:]
    coincident = differences==0
    coefficients = weights / np.where(coincident,1.0,differences)
    matched = np.any(coincident,axis=1)
    coefficients[matched] = coincident[matched]
    return coefficients/coefficients.sum(axis=1)[:,None]


def kernel_operator(detuning, order):
    positions = (1-np.cos(np.pi*np.arange(order+1)/order))/2
    quadrature,weights = leggauss(2*order)
    quadrature,weights = (quadrature+1)/2,weights/2
    phases = np.arange(4)*np.pi/2
    count = len(positions)
    kernel = np.empty((4,count,4,count))
    force = np.empty((4,count),dtype=np.complex128)
    for index,u in enumerate(positions):
        v = u*quadrature
        source_phase = phases[:,None]-detuning*v[None,:]
        target_phase = phases-detuning*u
        xx,yy = np.cos(source_phase),np.sin(source_phase)
        x,y = np.cos(target_phase),np.sin(target_phase)
        interpolation = evaluation_rows(positions,v)
        exponent = 2*xx[None,:,:]*(x[:,None,None]-xx[None,:,:])
        exponent += yy[None,:,:]*(y[:,None,None]-yy[None,:,:])
        quadrature_rows = np.exp(exponent)*weights[None,None,:]
        row_mass = quadrature_rows.sum(axis=(1,2))
        kernel[:,index,:,:] = (quadrature_rows @ interpolation)/row_mass[:,None,None]
        # [g_c(u)/u] at u=0 is defined by its continuous extension.
        scaled_label = np.exp(-2j*detuning*u)*np.sinc(2*detuning*u/np.pi)
        force[:,index] = 4*scaled_label/row_mass
    dimension = 4*count
    flat_kernel = kernel.reshape((dimension,dimension))
    np.testing.assert_allclose(flat_kernel.sum(axis=1),1,atol=2e-13,rtol=0)
    return flat_kernel,force.ravel()


def response(detuning, order, depths):
    kernel,force = kernel_operator(detuning,order)
    # Split real and imaginary parts to retain real matrix multiplication.
    forcing = np.column_stack((force.real,force.imag))
    current = np.zeros_like(forcing)
    terminal = []
    for _ in range(depths):
        current += forcing-kernel@current
        values = current.reshape((4,order+1,2))[:,-1,:]
        terminal.append(values[:,0]+1j*values[:,1])
    terminal = np.asarray(terminal)
    np.testing.assert_allclose(terminal[:,:2],terminal[:,2:],atol=1e-10,rtol=0)
    return terminal


def zero_detuning_reference(depths):
    a,b,c,d = 1+math.exp(-4),2*math.exp(-1),2*math.exp(-2),1+math.exp(-2)
    matrix = np.array([[a,b],[c,d]])
    operator = matrix/matrix.sum(axis=1)[:,None]
    fixed = np.linalg.solve(matrix,np.full(2,4.0))
    transient = fixed.copy()
    terminal = []
    for _ in range(depths):
        transient = transient-operator@transient
        terminal.append(np.tile(fixed-transient,2))
    return np.asarray(terminal)


def summarize(terminals, orders, depths):
    last = terminals[-1]
    differences = [float(np.max(np.abs(a-b))) for a,b in zip(terminals,terminals[1:])]
    amplitudes = np.abs(last)
    panels = []
    for axis in range(2):
        a = amplitudes[:,axis]
        peak = int(np.argmax(a))
        panels.append({"axis":axis,"first_layer":float(a[0]),"peak":float(a[peak]),
                       "peak_layer":peak+1,"max_layers_1_to_64":float(a[:64].max()),
                       "max_after_64":float(a[64:].max()) if depths>64 else None,
                       "last_layer":float(a[-1])})
    return {"orders":list(orders),"depths":depths,"mesh_disagreement":differences,"axis":panels}


def main(detunings=DETUNINGS,orders=ORDERS,depths=256):
    report(plan=[{"phase":"volterra-detunings","of":len(detunings),"unit":"scaled detunings"}])
    for index,c in enumerate(detunings,1):
        samples = [response(c,order,depths) for order in orders]
        result = summarize(samples,orders,depths)
        if c==0:
            control = np.max(abs(samples[-1]-zero_detuning_reference(depths)))
            assert control<1e-10
            result["zero_detuning_control_error"] = float(control)
        if c==math.pi/2:
            assert np.max(abs(samples[-1][0]))<1e-12
        print(json.dumps({"detuning":c,**result},allow_nan=False),flush=True)
        report(phase="volterra-detunings",step=index,of=len(detunings),unit="scaled detunings",
               m={"detunings_completed":index})


if __name__=="__main__":
    main()
