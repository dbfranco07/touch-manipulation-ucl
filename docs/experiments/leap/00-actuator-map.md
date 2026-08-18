# E0 — what the shipped LEAP model actually gives you

```
uv run experiments/leap/e0_drive.py                  # menagerie scene
uv run experiments/leap/e0_drive.py --scene task     # our hand+cube scene
```

## The control interface

16 `<position>` actuators, one per joint, declared in `right_hand.xml` lines
111-132. `data.ctrl[i]` is a **position target in radians**, not a torque. The
entire controller is `kp=3.0, kv=0.01`, set once in the actuator defaults.

| group | actuators | ctrlrange (rad) |
|---|---|---|
| `{if,mf,rf}_mcp` | knuckle flexion | -0.314 … +2.230 |
| `{if,mf,rf}_rot` | abduction/adduction — LEAP's actual mechanical contribution | -1.047 … +1.047 |
| `{if,mf,rf}_pip` | | -0.506 … +1.885 |
| `{if,mf,rf}_dip` | | -0.366 … +2.042 |
| `th_cmc`, `th_axl` | | -0.349 … +2.094 |
| `th_mcp` | | -0.470 … +2.443 |
| `th_ipl` | | -1.340 … +1.880 |

`kp=3.0` is not arbitrary: `LEAP_Hand_Sim`'s `cfg/task/LeapHandRot.yaml`
randomizes the P gain over 2.9-3.1 and the D gain over 0.09-0.11. The menagerie
model's servo gains were taken from the authors' training config.

## The absences

This is the part that matters for the reproducibility audit. Running the script
against the shipped `scene_right.xml`:

```
free joints           0   (movable objects; 0 = nothing to manipulate)
touch sensors         0
sites                 0   (a touch sensor needs one to attach to)
sensors (all types)   16  (all jointpos)
timestep              0.002  (500 Hz)
actuators with no torque limit   16/16
```

So `mujoco_menagerie/leap_hand` ships:

- **no object and no task.** `scene_right.xml` is the hand plus a checkerboard
  floor. Every published LEAP result supplies its own scene, object set and
  initial-state distribution.
- **no wrist and no arm.** The palm is welded to the world. This matters for the
  `n_dof` tie-break rule still open in `docs/survey/coding-schema.md` §B: the
  simulation makes the same "the wrist is not part of the hand" choice the
  datasheet coding does, but silently.
- **no torque limits.** 16/16 actuators are unbounded. Quantified in
  [01](01-torque-ceiling.md).
- **no tactile, and nothing to attach tactile to.** Not merely zero `touch`
  sensors — zero `<site>` elements. Anyone adding tactile to this hand invents the
  geometry themselves. Quantified in [03](03-touch-sensitivity.md).

The model is well-tuned where it *does* commit to something: `friction=.2` on the
body, `.5` on the fingertips, `solref="0.0001 1"`, elliptic friction cone,
`impratio=100`. Do not repeat the survey's draft claim that LEAP's contact
parameters are untuned — that is true of other menagerie hands, not this one
(`sim_fidelity.csv` already records `geoms_default_friction=0` for `leap_hand`).

## Scene geometry

Fingertip world positions at `qpos=0`, from the script:

```
if_ds    [ 0.0822 -0.0226  0.1195]
mf_ds    [ 0.0821  0.0228  0.1195]
rf_ds    [ 0.0821  0.0682  0.1195]
th_ds    [-0.0823 -0.0767  0.1069]
palm     [ 0.      0.      0.1   ]
```

The palm sits at z=0.100 with its +z axis up, and flexing any `mcp` raises the
fingertip toward +z — the hand is palm-up in the world frame. That is why
`models/_task_world.xml` starts the cube at `(0.012, -0.020, 0.165)`: it drops
onto the palm and the fingers curl up around it.
