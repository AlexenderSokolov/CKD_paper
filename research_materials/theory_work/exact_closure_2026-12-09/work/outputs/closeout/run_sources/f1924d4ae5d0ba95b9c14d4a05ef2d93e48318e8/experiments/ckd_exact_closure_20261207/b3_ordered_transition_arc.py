"""Floating-point diagnostic of the actual B3.6 ordered contour contribution."""

import json
import sys

import numpy as np
from numpy.polynomial.legendre import leggauss


ROOT = np.cbrt(2.0)
ALPHA = 2 * np.pi * np.array([ROOT - 1, ROOT**2 - 1])
CROSS = np.diag([0.75, 0.25])
METRIC = np.block([[2 * np.eye(2), CROSS], [CROSS, 2 * np.eye(2)]])
LATE_THRESHOLDS = np.array([1.0, 2.0])


def coordinates(angles):
    return np.stack(
        (np.cos(angles[:, 0]), np.sin(angles[:, 0]),
         np.cos(angles[:, 1]), np.sin(angles[:, 1])),
        axis=1,
    )


class ActualPrefix:
    def __init__(self, size, grid_size):
        theta = np.arange(size)[:, None] * ALPHA
        angles = np.arange(grid_size) * (2 * np.pi / grid_size)
        grid = np.stack(np.meshgrid(angles, angles), axis=-1).reshape(-1, 2)
        state, sample = coordinates(theta), coordinates(grid)
        self.labels = np.cos(theta[:, 0] + ALPHA[0])
        grid_labels = np.cos(grid[:, 0] + ALPHA[0])

        log_kernel = state @ METRIC @ state.T
        self.xi = np.exp(-np.diag(log_kernel) / 2)
        self.gram = np.exp(log_kernel) * self.xi[:, None] * self.xi[None, :]
        self.q = np.tril(np.exp(log_kernel) * self.xi[None, :] ** 2)
        self.masses = self.q.sum(axis=1)

        grid_kernel = sample @ METRIC @ sample.T
        grid_xi = np.exp(-np.diag(grid_kernel) / 2)
        q_grid = np.exp(grid_kernel) * grid_xi[None, :] ** 2
        balance = np.sqrt(q_grid.mean(axis=1)) * grid_xi
        symmetric = (
            np.exp(grid_kernel) * (grid_xi**2 / balance)[:, None]
            * (grid_xi**2 / balance)[None, :] / len(grid)
        )
        spectrum, vectors = np.linalg.eigh(symmetric)
        self.spectrum = np.clip(spectrum, 0, 1)
        self.spectral_labels = vectors.T @ (balance * grid_labels)
        self.read_grid = np.exp(state @ METRIC @ sample.T) * grid_xi[None, :] ** 2
        self.average_mass = self.read_grid.mean(axis=1)
        self.read_grid = (self.read_grid / self.read_grid.sum(axis=1)[:, None]) @ (
            vectors / balance[:, None]
        )

    def readout(self, p):
        a = self.read_grid @ (self.spectral_labels / (1 + p * self.spectrum))
        f = self.labels - p * a
        b = self.masses * a - self.q @ f
        direct = np.empty(len(f), dtype=complex)
        for t, mass in enumerate(self.masses):
            direct[t] = (
                self.xi[t] * b[t] - p * (self.gram[t, :t] @ direct[:t])
            ) / (mass + p)

        # Track coefficients of v in the actual normalized Fock features;
        # a column of gram gives the exact change in all its test projections.
        v_coefficients = np.zeros(len(f), dtype=complex)
        v_coefficients[-1] = 1
        projection = self.gram[:, -1].astype(complex)
        haar_projection = self.xi * self.average_mass
        mean_f = haar_projection * a
        balance_one = self.q.sum(axis=1) * self.xi
        history = 0j
        ordered = np.zeros(4, dtype=complex)
        late_parts = np.zeros((len(LATE_THRESHOLDS), 2), dtype=complex)
        relative_slot = np.arange(1, len(f) + 1)[:, None] / abs(p)
        ramp = np.clip(relative_slot - LATE_THRESHOLDS, 0, 1)
        late_weights = ramp**3 * (10 - 15 * ramp + 6 * ramp**2)
        ordered[1] = -(
            self.gram[-1, :-1] @ (self.xi[:-1] * f[:-1]) - (len(f) - 1) * mean_f[-1]
        )
        for t in range(len(f) - 2, -1, -1):
            d = p / (self.masses[t] + p)
            weight = d * projection[t].conjugate()
            history += weight * self.xi[t] * b[t]
            ordered[0] += a[t] * weight * (balance_one[t] - (t + 1) * haar_projection[t])
            change = d.conjugate() * projection[t]
            v_coefficients[t] -= change
            projection -= change * self.gram[:, t]
            same_slot = self.xi[t] * f[t] * projection[t].conjugate()
            haar_mean = -np.vdot(v_coefficients, mean_f)
            ordered[2] += same_slot
            ordered[3] += haar_mean
            late_parts += late_weights[t, :, None] * np.array([same_slot, haar_mean])
        denominator = self.masses[-1] + p
        terminal = self.xi[-1] * b[-1]
        ordered_terminal = (terminal - ordered.sum()) / denominator
        adjoint_terminal = (terminal - history) / denominator
        defect = max(abs(direct[-1] - adjoint_terminal), abs(direct[-1] - ordered_terminal))
        assert defect < 1e-9
        return ordered_terminal, defect, -late_parts / denominator


def integrate(prefix, order):
    size = len(prefix.labels)
    low = 2 * size**0.72
    high = min(1.45 * low, 0.85 * size)
    tau = 2 / size + 1 / size**2
    nodes, weights = leggauss(order)
    signed = absolute = defect = 0.0
    late = np.zeros((len(LATE_THRESHOLDS), 3))
    for node, weight in zip(nodes, weights):
        radius = low + (node + 1) * (high - low) / 2
        real = (tau * radius**2 - 1) / 2
        imaginary = np.sqrt(radius**2 - real**2)
        p = real + 1j * imaginary
        derivative = tau * radius + 1j * (radius - real * tau * radius) / imaginary
        assert imaginary**2 >= 2 * np.max(prefix.masses)
        value, error, late_parts = prefix.readout(p)
        arc_factor = (p / (1 + p)) ** (-size) * derivative
        integrand = value * arc_factor
        parts = late_parts * arc_factor
        combined = parts.sum(axis=1)
        late[:, 0] += weight * combined.imag
        late[:, 1] += weight * np.abs(combined)
        late[:, 2] += weight * np.abs(parts).sum(axis=1)
        signed += weight * integrand.imag
        absolute += weight * abs(integrand)
        defect = max(defect, error)
    scale = (high - low) / (2 * np.pi)
    return {
        "shell": [low, high], "signed": signed * scale,
        "absolute": absolute * scale, "max_readout_defect": defect,
        "late": [
            {"threshold": threshold, "signed": row[0], "absolute_combined": row[1],
             "absolute_separate": row[2]}
            for threshold, row in zip(LATE_THRESHOLDS, late * scale)
        ],
    }


def main(sizes, grids, orders):
    total = len(sizes) * len(grids) * len(orders)
    print('::orx:: ' + json.dumps({"plan": [{"phase": "ordered-shell", "of": total}]}), flush=True)
    step = 0
    for size in sizes:
        for grid in grids:
            prefix = ActualPrefix(size, grid)
            for order in orders:
                row = integrate(prefix, order)
                print(json.dumps({"T": size, "grid": grid, "order": order, **row}), flush=True)
                step += 1
                print('::orx:: ' + json.dumps({
                    "phase": "ordered-shell", "step": step, "of": total,
                    "m": {"scans": step, "readout_defect": row["max_readout_defect"]},
                }), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--smoke"]:
        main((128,), (8,), (4,))
    else:
        main((128, 256, 512), (16, 24), (24, 48))
