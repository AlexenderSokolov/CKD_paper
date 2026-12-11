"""Time and size the kernel-power recursion up to degree 63 (memory probe)."""
import sys, time
from collections import defaultdict

KERNEL_STEPS = (
    (1, 0, 1, 0, 8), (-1, 0, -1, 0, 8),
    (0, 1, 0, 1, 8), (0, -1, 0, -1, 8),
    (1, 0, 0, 1, 2), (-1, 0, 0, -1, 2),
    (0, 1, 1, 0, 2), (0, -1, -1, 0, 2),
    (1, 0, 0, -1, 1), (-1, 0, 0, 1, 1),
    (0, 1, -1, 0, 1), (0, -1, 1, 0, 1),
)

def next_kernel_power(previous):
    power = defaultdict(int)
    for (a, b, c, d), coefficient in previous.items():
        for e, f, g, h, weight in KERNEL_STEPS:
            power[a + e, b + f, c + g, d + h] += coefficient * weight
    return dict(power)

power = {(0, 0, 0, 0): 1}
total = 0.0
for p in range(1, 64):
    t = time.perf_counter()
    power = next_kernel_power(power)
    dt = time.perf_counter() - t
    total += dt
    if p % 4 == 0 or p >= 60:
        print(f"p={p} terms={len(power)} step={dt:.1f}s total={total:.1f}s", flush=True)
print(f"TOTAL kernel recursion to p=63: {total:.1f}s", flush=True)
