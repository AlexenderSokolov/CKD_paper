"""Certify finite box distances for the fixed A1 pair (sqrt(2)-1, 2-sqrt(3))."""

from bisect import bisect_left
import json
from math import isqrt
import sys


BITS = 160
SCALE = 1 << BITS
# Integer shifts are immaterial modulo one. Each modular slope differs from
# the actual one, modulo one, by less than one unit at this scale.
FIRST = isqrt(2 * SCALE**2) % SCALE
SECOND = -isqrt(3 * SCALE**2) % SCALE
MAX_HEIGHT = 1 << 17
PHASE = "certify-box-distances"


def circle_distance(value):
    residue = value % SCALE
    return min(residue, SCALE - residue)


class GrowingResidues:
    """Store residues with index in [-height, height] in a Fenwick tree."""

    def __init__(self, slope, max_height):
        self.entries = sorted(
            ((index * slope) % SCALE, index)
            for index in range(-max_height, max_height + 1)
        )
        self.residues = [residue for residue, _ in self.entries]
        self.rank = [0] * len(self.entries)
        for position, (_, index) in enumerate(self.entries, 1):
            self.rank[index + max_height] = position
        self.counts = [0] * (len(self.entries) + 1)
        self.max_height = max_height
        self.insert(0)

    def insert(self, index):
        position = self.rank[index + self.max_height]
        while position < len(self.counts):
            self.counts[position] += 1
            position += position & -position

    def prefix_count(self, position):
        count = 0
        while position:
            count += self.counts[position]
            position -= position & -position
        return count

    def select(self, order):
        """Return the zero-based position of the one-based active order."""
        position = 0
        step = 1 << (len(self.entries).bit_length() - 1)
        while step:
            candidate = position + step
            if candidate < len(self.counts) and self.counts[candidate] < order:
                position = candidate
                order -= self.counts[candidate]
            step >>= 1
        return position

    def nearest(self, target, height):
        self.insert(height)
        self.insert(-height)
        smaller = self.prefix_count(bisect_left(self.residues, target))
        count = 2 * height + 1
        neighbors = (self.select(smaller or count), self.select(smaller % count + 1))
        return min(
            (circle_distance(self.entries[position][0] - target), self.entries[position][1])
            for position in neighbors
        )


def box_minima(max_height):
    first = GrowingResidues(FIRST, max_height)
    second = GrowingResidues(SECOND, max_height)
    best = None
    for height in range(1, max_height + 1):
        x_side, y = second.nearest((-height * FIRST) % SCALE, height)
        y_side, x = first.nearest((-height * SECOND) % SCALE, height)
        perimeter = min((x_side, height, y), (y_side, x, height))
        best = min(best, perimeter) if best is not None else perimeter
        yield height, best


def verify_small_boxes():
    for height, (distance, x, y) in box_minima(32):
        direct = min(
            circle_distance(i * FIRST + j * SECOND)
            for i in range(-height, height + 1)
            for j in range(-height, height + 1)
            if i or j
        )
        assert max(abs(x), abs(y)) <= height and (x or y)
        assert distance == direct == circle_distance(x * FIRST + y * SECOND)


def emit(**values):
    print("::orx:: " + json.dumps(values), flush=True)


def run(max_height):
    verify_small_boxes()
    # The effective A1 bound separates two distinct distances by at least
    # 7^-3 (2Q)^-3, unless their integer labels differ only by sign.
    assert 4 * max_height * (14 * max_height)**3 < SCALE
    print(json.dumps({"scale": SCALE, "max_height": max_height, "direct_check_height": 32}))
    emit(plan=[{"phase": PHASE, "of": max_height, "unit": "heights"}])
    emit(phase=PHASE, step=0, of=max_height)
    previous_distance = SCALE
    smallest_lower = smallest_upper = SCALE
    lower_height = upper_height = 0
    record_count = 0
    for height, (distance, x, y) in box_minima(max_height):
        error = 2 * height
        lower = distance - error
        upper = distance + error
        assert lower > 0
        scaled_lower, scaled_upper = lower * height**2, upper * height**2
        if scaled_lower < smallest_lower:
            smallest_lower, lower_height = scaled_lower, height
        if scaled_upper < smallest_upper:
            smallest_upper, upper_height = scaled_upper, height
        record = distance < previous_distance
        record_count += int(record)
        previous_distance = distance
        checkpoint = height & (height - 1) == 0 or height == max_height
        if record or checkpoint:
            print(json.dumps({
                "height": height,
                "record": record,
                "witness": [x, y],
                "distance_scaled_interval": [lower, upper],
                "height_squared_distance_scaled_interval": [scaled_lower, scaled_upper],
            }), flush=True)
        if checkpoint:
            emit(step=height, m={
                "certified_heights": height,
                "height_squared_distance": scaled_upper / SCALE,
                "min_height_squared_distance": smallest_upper / SCALE,
            })
    print(json.dumps({
        "height_squared_distance_min_scaled_interval": [smallest_lower, smallest_upper],
        "bound_heights": [lower_height, upper_height],
        "record_count": record_count,
    }), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--smoke"]:
        verify_small_boxes()
    else:
        run(MAX_HEIGHT)
