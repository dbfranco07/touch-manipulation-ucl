# E1 — the LEAP model's grip strength is not physically bounded

```
uv run experiments/leap/e1_torque_ceiling.py --csv
```
Data: [`01-torque-ceiling.csv`](01-torque-ceiling.csv)

## Setup

The menagerie LEAP model's 16 `<position>` actuators have no `forcerange`. A
position servo with no torque limit produces whatever torque the tracking error
demands, so commanding the fingers to close *further than the object allows* makes
the hand arbitrarily strong — which is exactly what a saturating policy output
does.

We sweep **squeeze depth**: extra radians added to the flexion targets beyond the
nominal grasp. For each depth we run the grasp twice — once as shipped, once with
every actuator clamped to the real servo's stall torque — and measure peak joint
torque and, when the cube is still held, a simulated pull-out force.

**Datasheet anchor.** ROBOTIS XC330-M288-T (`robotis-2026-xc330-datasheet`,
`sources.md` #38): stall torque **0.69 N·m @ 3.7 V, 0.93 N·m @ 5.0 V
(recommended), 1.10 N·m @ 6.0 V**. We compare against 0.93. Note this is *stall*,
an absolute momentary ceiling; continuous torque is a fraction of it. Comparing
against stall is generous to the simulator, so exceedances are conservative.

**Hardware anchor.** `shaw-2023-leap` Table III reports a measured pull-out force
of **19.5 N** for the real hand — the only force number the paper publishes, and a
rare direct sim-vs-hardware comparison point.

## Result

| squeeze depth (rad) | condition | peak torque (N·m) | × stall | joints over stall | cube held | pull-out (N) |
|---|---|---|---|---|---|---|
| 0.0 | as shipped | 0.153 | 0.16 | 0 | yes | 5.1 |
| 0.2 | as shipped | 0.619 | 0.67 | 0 | yes | 10.1 |
| 0.3 | as shipped | 0.733 | 0.79 | 0 | yes | 10.5 |
| 0.5 | as shipped | 1.147 | **1.23** | 1 | no (ejected) | — |
| 0.5 | clamped | 0.930 | 1.00 | 0 | no (ejected) | — |
| 0.7 | as shipped | 1.497 | **1.61** | 6 | no (ejected) | — |
| 1.0 | as shipped | **2.922** | **3.14** | **10** | no (ejected) | — |
| 1.0 | clamped | 0.930 | 1.00 | 0 | **yes** | **22.2** |

Rows at depth ≤ 0.3 are identical in both conditions, as they must be — the clamp
only binds once the demanded torque exceeds it.

## What this shows

**1. The model exceeds the hardware by up to 3.14x, on 10 of 16 joints.** The
survey's draft claim ("LEAP's actuators have unlimited force range, so a policy can
command torques the real Dynamixels cannot produce") is confirmed and now has a
number attached. The crossing point is a squeeze depth of 0.5 rad — well inside
the ctrlrange, not an extreme command.

**2. More interestingly, the unlimited model is wrong in the *unfavourable*
direction at high squeeze.** At depth 1.0 the as-shipped model **ejects** the cube
(peak 2.92 N·m, cube leaving at 0.137 m/s) while the torque-limited model **holds
it, at 22.2 N pull-out — 1.14x the real hand's measured 19.5 N**. The naive
expectation is that removing torque limits makes the simulated hand
unrealistically capable. Here it makes it unrealistically *clumsy*: excess torque
converts into contact energy that throws the object out of the grasp. A policy
trained in the shipped model would learn to avoid deep squeezing for a reason that
does not exist on the real hand.

**3. The clamped model lands within 14% of the paper's measured pull-out force.**
One point of agreement on one object is not a validation, but it is the closest
sim-vs-datasheet anchor we have, and it points the same way as (2): the torque
limit is doing real work.

## Caveats

- Ejection is not purely torque-driven: at depths 0.5 and 0.7 *both* conditions
  eject. Only at 1.0 does the clamp rescue the grasp. The relationship is
  non-monotone and we do not claim a threshold.
- One object, one grasp, one scene. This shows the quantity moves, not how much it
  moves in general.
- `pullout_force_n` is reported as `not grasped` rather than a number whenever the
  cube was already loose, so those rows cannot be misread as grip strengths.

## For the survey

Feeds the capability-requirement matrix as an actuator-torque-headroom cell:
*RL-sim2real on a fully-actuated servo hand requires modelled torque limits; the
shipped community model omits them, and the omission changes the sign of the
sim-to-real error, not just its magnitude.*

Also: `docs/hardware/hands.csv` should gain the XC330 stall torque under
`robotis-2026-xc330-datasheet`. It is currently absent from the repo, though the
source key is already registered.
