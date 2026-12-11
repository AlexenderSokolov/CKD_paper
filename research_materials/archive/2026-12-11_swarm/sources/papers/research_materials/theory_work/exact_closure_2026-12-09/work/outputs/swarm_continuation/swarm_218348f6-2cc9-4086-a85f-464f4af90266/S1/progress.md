# S1 progress log — @argon

Baseline `6004e0199e28be877ad0c91f58640f66c2473783`. Output root `swarm_218348f6-2cc9-4086-a85f-464f4af90266/S1/`.
One line per concrete unit; nothing here is a closure claim.

## Unit 1 (cross-lab verification, completed before S1)

Independently re-ran the checkpoint-08 verifier in WSL `DS-Lite-Ubuntu-24.04`, byte-stable output
`checks/cp08_replay_independent.json` (1,634 bytes, SHA-256 `f4efd8eb6754727942b2b376c7310d4fbd158544793a295477ebd29f9a45eb1b`):
checkpoint 8, `INCOMPLETE`, `accepted_original=53`, `new_parent_closures=0`, 8 accepted scoped packets,
16 independent receipts, 125 unique bound files, spectral tube replay `009150e3f48424d5943e66f97c2d8415b607ea263fc93a54b98deca139f6cd32`.
Full `verify_handoff.py` under WSL: exit 0, `READY_FOR_SWARM`, math baseline `25800133932…`, original resume gate exit 2 with `integrity_valid=true`. Agrees with the run `16d4142e-380c-4ab0-8147-5274587218c3` claims.

## Unit 2 (S1 entry, this unit)

Wrote `gap_analysis.md` (12,122 bytes, SHA-256 `c3d6fc0102198d8db6f48a8f8d2c0e3e7c56d6f2dd0add1b3a22d6adc7e7bdb6`):
coverage union O1–O14 with file hashes, exact remaining domain (Gap A rank-one `[1/3,1/2]`, Gap B rank-`r≥2` `[β_r,1/2]`,
Gap C `β=1/2`, Gap D component-wise), last proved formulas, first missing proposition P1 (half-power entrance),
excluded routes, and planned method. Next: decide P1 at `β=1/2` from the last-crossing identity.

## Unit 3 (quantifier repair + first proposition published)

Coordinator correction applied. Three repairs, one new file.

1. `gap_analysis.md` revised to v02 (v01 kept unmodified at `546e8a3`). §6's half-power proposition is now
   `limsup_{x↓0} x log|R_h(x)| ≥ 0` for one physical component — the exact negation of the Gaussian flatness bound —
   instead of v01's "`log|R_h|/x^{−1}` unbounded above", which was `limsup = +∞` and strictly stronger, hence not
   equivalent and unusable as the target. The two-line equivalence (forward `x log|R_h| ≤ x log C − a`; backward from
   a `−2a` limsup) is written out in §5 so the equivalence is auditable without re-derivation.
2. Component quantifiers separated: (Q-some) / (Q-every) defined in §2, applied through §3–§8. Recorded that O2's
   contrapose is (Q-some)-triggered and delivers `Λ=1` at the norm level, that P1-every is a separate open branch
   (O13: components of one family oscillate differently), and that no norm argument transports between them.
3. §8 item 2 critical power corrected: the card's `β_r = 1/[1+(r+1)(r+2)/2]` gives `β_1=1/4`, **`β_2=1/7`**,
   `β_3=1/11`; v01's "rank-two `1/4`" had substituted `D_1=3` into the rank-two slot and is deleted. Added the
   endpoint fact: at `δ=0` the first margin `1−β−βD_r` and the adjacent-difference margin both vanish exactly at
   `β=β_r`, so the `δ→0` limit must be examined for a second-order margin per rank.

Also added, from primary reading recorded this unit: §4 Step 0 excludes the nonzero-Perron-mean class outright (O12
Theorem 1: rate 1, every phase, every integer schedule with `L→∞`, `L/T→0`), so every gap is a zero-mean-class
statement; and the structural fact that crossing eqs (6)→(8) are uniform in `β<1` — the `p>1` obstruction at
`β=1/2` comes only from the sector-saddle good-point lemma, not from the crossing sum.

New file `proposition_p1_v01.md`: P1-some stated at `β=1/2` in the corrected quantifier with its fixed data, its
three equivalent forms, what a proof must supply (including the explicit warning that an `exp(−Cx^{−θ})`, `θ>1`,
lower bound would be a false proof), the falsification criterion, and dependency hashes. Status OPEN; closes nothing.
Next: attempt P1-some along the crossing identity with the activity weight held in a bounded window at `β=1/2`.
