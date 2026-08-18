# LEAP Hand experiments

Sim-only MuJoCo experiments on the LEAP Hand, run against
`mujoco_menagerie/leap_hand`. No training, no hardware, no new dependencies
(`mujoco`, `numpy`, `imageio` only).

Two purposes, in this order:

1. Turn the three *static XML observations* in `docs/survey/README.md`'s
   sim-fidelity section into **measured** numbers. An inspection of a file is not
   evidence; a measurement is.
2. Learn how the LEAP stack actually works well enough to code other people's LEAP
   papers competently in Weeks 3-4.

Everything here uses one scripted grasp on one scene so the numbers are
comparable. Only the variable under test changes between runs. Nothing in
`mujoco_menagerie/` was modified — the tactile variant is generated into
`experiments/leap/models/`.

## Headline numbers

| # | Question | Answer |
|---|---|---|
| [00](00-actuator-map.md) | What does the shipped model give you? | 16 position actuators, `kp=3.0`, **16/16 with no torque limit**, 0 touch sensors, 0 sites, no object, no wrist, no task |
| [01](01-torque-ceiling.md) | Can the model command torques the hardware cannot produce? | Yes — up to **3.14x** the XC330-M288-T stall torque, on 10/16 joints. And the unlimited model *ejects* the cube where the torque-limited one holds it at 22.2 N |
| [02](02-control-rate.md) | Is `control_freq_hz = unclear` load-bearing? | Not for grasp success (48/48 conditions held). But grip strength varies **4.5x** (5.2-23.5 N) across timing choices nobody reports. Also: **LEAP's real control rate is 20 Hz**, published in a config file, not in any paper table |
| [03](03-touch-sensitivity.md) | How much does a tactile result depend on the unpublished sensor model? | Identical grasp, true contact force fixed at 61.4 N; **sensed peak ranges 37-201 N (5.4x)**. Fingertip-only coverage (11 of 25 hands) captures 26-120% of true contact force depending only on pad size |
| [04](04-reproduction-blockers.md) | Can we reproduce the LEAP paper's sim2real result? | The artifacts are unusually complete (checkpoint, env, reward, DR ranges, MIT). The blocker is external: **Isaac Gym Preview 4, discontinued by NVIDIA** |

## Running them

```bash
uv run experiments/leap/e0_drive.py --scene task --gif
uv run experiments/leap/e1_torque_ceiling.py --csv
uv run experiments/leap/e2_control_rate.py --csv
uv run experiments/leap/e3_touch_sensitivity.py --csv
```

Each `--csv` writes the numbered CSV in this directory. The markdown files are
written by hand from those CSVs and quote the command that produced them.

## What these do and do not support

These are **single-scene, single-object, single-grasp** measurements on one hand.
They are sufficient to show that a quantity *moves* under an unreported choice,
which is the survey's claim. They are **not** sufficient to state how much it
moves in general, and no number here should be reported without the scene it came
from. Following `docs/hardware/README.md`, anything the experiment could not
decide is written `unclear` or `not grasped` rather than left blank or guessed.

The scripted grasp in `_common.py:GRASP_PHASES` is ours, hand-tuned. It is not a
reproduction of any published LEAP result — see [04](04-reproduction-blockers.md)
for why no published one was available to copy.
