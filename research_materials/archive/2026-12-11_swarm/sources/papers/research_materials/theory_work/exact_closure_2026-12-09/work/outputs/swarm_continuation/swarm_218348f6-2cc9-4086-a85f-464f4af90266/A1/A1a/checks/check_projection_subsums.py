#!/usr/bin/env python3
"""Certify every subsum map for the biquadratic projection."""

import json
from itertools import combinations


BASIS = ("m", "a", "b", "d")
EMBEDDINGS = (
    (1, 1, 3),
    (-1, 1, 1),
    (1, -1, 1),
    (-1, -1, -1),
)
EXPECTED_KERNELS = {
    (1, 2): ("a", "b"),
    (1, 3): ("m", "a"),
    (2, 3): ("m", "b"),
    (0, 1, 2, 3): ("d",),
}


def main():
    total = 2 ** len(EMBEDDINGS) - 1
    stage = {"phase": "subsum-maps", "step": 0, "of": total, "unit": "subsets"}
    print("::orx:: " + json.dumps(stage), flush=True)
    terms = tuple(
        (coefficient, coefficient * sign_2, coefficient * sign_3, coefficient * sign_2 * sign_3)
        for sign_2, sign_3, coefficient in EMBEDDINGS
    )
    rows = []
    for size in range(1, len(terms) + 1):
        for subset in combinations(range(len(terms)), size):
            diagonal = tuple(
                sum(terms[index][coordinate] for index in subset)
                for coordinate in range(len(BASIS))
            )
            kernel = tuple(name for name, entry in zip(BASIS, diagonal, strict=True) if not entry)
            assert kernel == EXPECTED_KERNELS.get(subset, ()), (subset, diagonal, kernel)
            if size == len(terms):
                assert diagonal == (4, 4, 4, 0)
            rows.append({"subset": subset, "diagonal": diagonal, "free_coordinates_at_zero": kernel})
    proper_degeneracies = len(EXPECTED_KERNELS) - 1
    print(json.dumps({"subsets_checked": len(rows), "proper_degeneracies": proper_degeneracies, "maps": rows}))
    measures = {"subsets_checked": len(rows), "proper_degeneracies": proper_degeneracies}
    print("::orx:: " + json.dumps({"step": total, "m": measures}), flush=True)


if __name__ == "__main__":
    main()
