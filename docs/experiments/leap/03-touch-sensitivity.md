# E3 — a tactile reading is mostly a property of the sensor model, not the grasp

```
uv run experiments/leap/e3_touch_sensitivity.py --csv
```
Data: [`03-touch-sensitivity.csv`](03-touch-sensitivity.csv)

## The question

No hand in `docs/survey/sim_fidelity.csv` has a single touch sensor. The LEAP
model does not even have a `<site>` to attach one to. Yet tactile manipulation in
MuJoCo is a large and growing literature.

So every one of those results rests on a sensor model the authors wrote
themselves and did not release. MuJoCo's `mjSENS_TOUCH` sums the normal forces of
contacts falling **inside a site's volume**, which makes the reading a direct
function of three choices made by eye:

- **which links are instrumented** — the `tactile_coverage` column of `hands.csv`
- **how large each sensitive patch is**
- **the contact stiffness (`solref`) of the geoms being touched**

`e3_touch_sensitivity.py` generates the sites the model lacks, sweeps those three
choices, and runs the **identical** scripted grasp for each. It also computes a
**sensor-independent ground truth**: the total normal force between cube and hand
straight out of the contact solver via `mj_contactForce`. That quantity exists
whether or not anyone models a sensor, so each configuration can be scored on how
much of the real contact force it actually saw.

Coverage classes use the survey's own vocabulary from `coding-schema.md`
(`fingertip` / `fingertip+phalanx` / `full-hand`). Site radius is expressed as a
multiple of each collision geom's own bounding radius, not as an absolute size, so
that every configuration is a *defensible* instrumentation rather than a mistake.

## Result

True peak contact force is **61.4 N in every as-shipped row** — the physics never
changed.

| coverage | site scale | solref | sensors | fired | sensed peak (N) | captured |
|---|---|---|---|---|---|---|
| fingertip | 1.0 | as shipped | 16 | 5 | 37.4 | **26.3%** |
| fingertip | 1.5 | as shipped | 16 | 7 | 107.5 | 73.7% |
| fingertip | 2.5 | as shipped | 16 | 11 | 193.6 | **120.1%** |
| fingertip+phalanx | 1.0 | as shipped | 42 | 7 | 48.3 | 38.1% |
| fingertip+phalanx | 1.5 | as shipped | 42 | 11 | 140.1 | 103.6% |
| full-hand | 1.0 | as shipped | 71 | 12 | 103.4 | 137.9% |
| full-hand | 1.5 | as shipped | 71 | 18 | 201.1 | **251.4%** |
| full-hand | 1.5 | MuJoCo default | 71 | 18 | 185.3 | 248.1% |

> **Same grasp, same object, same contact geometry. Sensed peak force ranges
> 37.4 N to 201.1 N — a 5.4x spread — against a fixed 61.4 N of real contact.**

## Three specific things this exposes

**1. Fingertip-only sensing captures 26-120% of contact force depending purely on
pad size.** 11 of the 25 hands in `hands.csv` are `fingertip` coverage — the modal
choice in the field. On this grasp the number you report is set more by how
generously you drew the pad than by what the hand did.

**2. Overlapping pads double-count, silently.** Every reading above 100% is a
single contact falling inside more than one site and being summed once per site.
MuJoCo does not warn about this. `full-hand` at scale 1.5 reports **2.5x the true
contact force** and looks entirely plausible in isolation — there is no internal
signal that anything is wrong. Any paper summing per-taxel MuJoCo touch readings
into a "total contact force" observation may be feeding its policy a systematically
inflated number.

**3. Contact in a power grasp is not on the fingertips.** Inspecting the contact
set directly: the cube touches the **palm**, the **index finger base (`if_bs`)**
and the **thumb proximal (`th_px`)` — with only one fingertip contact. This is why
`fingertip` coverage misses so much, and it is a structural mismatch between where
the field puts sensors (11/25 hands, fingertips only) and where a grasp actually
makes contact.

## A methodological aside worth keeping

The first version of this script placed sites at hand-typed pad coordinates. It
missed the thumb pad by 2.5 cm and confidently reported **0.000 N** of tactile
force for a grasp that was demonstrably holding a cube — no error, no warning, a
clean-looking table. That is not a hypothetical failure mode for unvalidated
sensor models; it happened here, in an afternoon, and was only caught because a
sensor-independent ground truth existed to check against. The fix (place sites off
compiled geom geometry, always compute ground truth) is in the script's docstring.

**This is the strongest argument for the survey's reproducibility axis that these
experiments produced.** Not "researchers might be sloppy" — rather: MuJoCo tactile
has no validation surface, so a wrong sensor model and a right one produce
equally publishable tables.

## Caveats

- One grasp, one object, one hand. Shows the quantity moves; does not establish
  how much it moves in general.
- `mjSENS_TOUCH` is one of several ways to model tactile (contact-point readouts
  and custom skin models are others). This result is specific to the site-based
  sensor, which is the one MuJoCo makes easiest and therefore the common choice.
- The `solref` row changes true contact force too (61.4 → 57.1 N), so that row
  varies two things at once and its `captured` value should not be compared
  directly against the others.

## For the survey

- Capability-requirement matrix: a tactile-policy row cannot cite a required
  "tactile density" from simulation results, because the simulated density is not
  a hardware property.
- Reproducibility audit: add a coded field for **sensor model released** (site
  geometry / taxel layout), separate from `sim_model_released`. A released URDF
  plus an unreleased sensor model is not a reproducible tactile result.
- Supports notebook finding #5 (open-source hands are the least instrumented) and
  #6 (14/92 hands document both contact sensing and force control, one of them
  open-source, zero in the paper corpus).
