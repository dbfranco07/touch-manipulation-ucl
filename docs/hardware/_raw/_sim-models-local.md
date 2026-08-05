# Sim-model ground truth (local, not researched)

Filled by reading `mujoco_menagerie/` and `docs/survey/sim_fidelity.csv` in this repo.
No web sources involved — this is the one part of `docs/hardware/` that is directly
verifiable by running `uv run sample/audit_hand_models.py`.

Source key for all of it: `menagerie-local` (type: `datasheet`, i.e. first-party model
files vendored at `mujoco_menagerie/`).

## `menagerie_dir` / `sim_model_mjcf` per hand

| hand_name | menagerie_dir | sim_model_mjcf | model file |
|---|---|---|---|
| LEAP Hand | `leap_hand` | yes | `right_hand.xml`, `left_hand.xml` |
| Shadow Dexterous Hand | `shadow_hand` | yes | `right_hand.xml`, `left_hand.xml` |
| Shadow DEX-EE | `shadow_dexee` | yes | `shadow_dexee.xml` |
| Wonik Allegro Hand | `wonik_allegro` | yes | `right_hand.xml`, `left_hand.xml` |
| Tetheria Aero Hand Open | `tetheria_aero_hand_open` | yes | `right_hand.xml`, `left_hand.xml` |
| Sharpa Wave | `sharpa_wave` | yes | `right_hand.xml`, `left_hand.xml` |
| Robotiq 2F-85 | `robotiq_2f85`, `robotiq_2f85_v4` | yes | `2f85.xml` (two independent models) |
| Franka Hand | `franka_emika_panda` | yes | `hand.xml`, `mjx_hand.xml` |
| ORCA Hand | none | TBD-web | not in menagerie |
| RUKA Hand | none | TBD-web | not in menagerie |
| Inspire RH56 | none | TBD-web | not in menagerie |
| PSYONIC Ability Hand | none | TBD-web | not in menagerie |
| Schunk SVH | none | TBD-web | not in menagerie |
| Barrett BH8-282 | none | TBD-web | not in menagerie |

`none` means *not in this repo's menagerie checkout*. A model may still exist elsewhere;
that is what the `sim_model_mjcf` / `sim_model_urdf` web research resolves.

## Model revision mismatch — carry this into the write-up

The menagerie models are **older hardware revisions than the ones most recent papers use**.
This matters because a paper that says "Allegro Hand" and a MuJoCo result that says
"wonik_allegro" may not be the same device.

| menagerie model | revision the model actually is | per |
|---|---|---|
| `shadow_hand` | **E3M5** | `mujoco_menagerie/shadow_hand/README.md` |
| `wonik_allegro` | **Allegro Hand V3** | `mujoco_menagerie/wonik_allegro/README.md` |
| `shadow_dexee` | release-time hardware, explicitly **without tactile sensors** | `mujoco_menagerie/shadow_dexee/README.md` |

The DEX-EE README states outright that the model "matches the hardware version at release
(without tactile sensors)" and that only joint-position actuators are implemented. So the
zero-touch-sensor result in `sim_fidelity.csv` is, for this hand at least, a documented
model limitation rather than an oversight — worth stating precisely rather than lumping it
in with the others.

## Provenance of the models themselves

Relevant to the reproducibility audit: most of these are **third-party conversions**, not
vendor-published models.

| model | derived from |
|---|---|
| `leap_hand` | community URDF at `dexsuite/dex-urdf`, via Drake `fix_inertia` |
| `shadow_hand` | URDF + assets provided directly by Shadow Robot (Apache-2.0) |
| `shadow_dexee` | assets provided directly by Shadow Robot (Apache-2.0) |
| `wonik_allegro` | community URDF at `simlabrobotics/allegro_hand_ros` |
| `robotiq_2f85` | community URDF at `ros-industrial/robotiq` |
| `robotiq_2f85_v4` | Robotiq STEP files, re-exported via Onshape + onshape-to-robot |
| `tetheria_aero_hand_open` | URDF, with tendons/pulleys/springs hand-authored to match the real cable routing |

Two hands come from the vendor (Shadow x2). The rest are volunteer conversions of
community URDFs, one of them re-derived from CAD by a third party. Whether the sim matches
the datasheet is therefore an open question for every non-Shadow row — which is exactly
what the week-5 datasheet comparison tests.

`tetheria_aero_hand_open` is the only model whose README claims the transmission was
deliberately matched to the physical mechanism (springs and pulleys with "the same
specifications" as the real hand). It is also the only one in `sim_fidelity.csv` with a
real tendon network (20 tendons, 7 actuators for 16 DoF). Treat it as the positive control.

## Cross-check against `sim_fidelity.csv`

Note the directory/model-name mismatch: the audit script reports `tetheria_aero_hand` while
the directory is `tetheria_aero_hand_open`, and reports `panda_hand` for
`franka_emika_panda/hand.xml`. Use `menagerie_dir` above as the canonical join key.

### The audit script is missing a hand

`sample/audit_hand_models.py` `MODELS` (lines 31-39) lists **seven** models.
`mujoco_menagerie/sharpa_wave/` exists in this checkout and is **not** in that dict, so it
is absent from `sim_fidelity.csv` and from the table in `docs/survey/README.md`.

Fix is one line in `MODELS`:

```python
"sharpa_wave": "sharpa_wave/right_hand.xml",
```

Not applied here — regenerating `sim_fidelity.csv` would desync the table pasted into
`docs/survey/README.md`, so both should be updated together as a deliberate edit.

### This strengthens the touch-sensor claim rather than weakening it

The obvious worry was that Sharpa Wave — a hand *sold as* a tactile hand — would be the
counterexample that breaks the survey README's "not one of these models has a single touch
sensor" line. Checked directly:

```
grep -c "touch" mujoco_menagerie/sharpa_wave/right_hand.xml   ->  0
```

Zero. And the menagerie README for it says the hand "integrates Sharpa's fingertip tactile
sensors **modelled here as the green elastomer pads** on each distal phalange."

So the tactile sensors are modelled as *geometry and material colour only* — visual pads
with no `touch` sensor element behind them. The claim gets stronger and more specific: the
count is now **eight of eight** models with zero touch sensors, and the single hand in the
set whose entire product identity is tactile sensing ships a model where the sensors are
decorative. That is a sharper sentence than the original and it is checkable in one grep.
