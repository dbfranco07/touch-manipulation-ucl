# Coding schema

One row per included paper. Mirror these columns into the
[Robot Hand Research Database](https://docs.google.com/spreadsheets/d/1YgJKcNyIDbm3zLT3dY8SDsc4k1eIHY7j/edit)
rather than starting a new tool.

**Rules.**
- Every field is either a value from its controlled vocabulary or `unclear`. Never
  guess. `unclear` is a *finding* - "34% of papers do not report their control
  frequency" is a publishable sentence.
- Do not read the related-work section or method derivations at Tier 1. Fill the row
  from the abstract, the hardware/setup section, and the experiments section. Budget
  10-15 min.
- If a field takes more than ~2 min to find, mark `unclear` and move on. The time
  cost of finding it *is* the reproducibility signal we are measuring.

## A. Identification

| Field | Type | Notes |
|---|---|---|
| `id` | string | first-author-year-keyword, e.g. `chen-2023-visual` |
| `title` | string | |
| `year` | int | |
| `venue` | string | |
| `lab` | string | Primary institution. Needed to detect single-lab clusters. |
| `coder` | H / S / L | Who coded this row |

## B. Hardware platform

| Field | Type | Notes |
|---|---|---|
| `hand_name` | string | e.g. `Allegro`, `Shadow Dexterous Hand`, `LEAP`, `custom`, `Panda parallel` |
| `hand_class` | `parallel` / `underactuated` / `fully-actuated-rigid` / `tendon-driven` / `soft` / `hybrid` | |
| `n_dof` | int | Kinematic DoF |
| `n_doa` | int | Actuated DoF. `n_dof != n_doa` is the underactuation signal. |
| `actuation` | `servo` / `BLDC-direct` / `tendon-remote` / `pneumatic` / `SEA` / `other` | |
| `backdrivable` | yes / no / unclear | Key discriminator for contact-rich policies |
| `joint_torque_sensing` | yes / no / unclear | |
| `platform_cost_usd` | int | Hand only, excluding arm. Best public estimate; note the source. |
| `cost_source` | string | URL or "estimated from BOM" or `unclear` |
| `arm` | string | e.g. `Franka Panda`, `UR5`, `none/fixed base` |

## C. Sensing

| Field | Type | Notes |
|---|---|---|
| `tactile_present` | yes / no | |
| `tactile_type` | `vision-based` / `resistive` / `capacitive` / `barometric` / `magnetic` / `force-torque-only` / `none` | |
| `tactile_coverage` | `fingertip` / `fingertip+phalanx` / `full-hand` / `none` | |
| `tactile_taxels` | int | Total channels, or image resolution for vision-based |
| `vision` | `none` / `wrist` / `third-person` / `both` | |
| `proprioception_only` | yes / no | |

## D. Method

| Field | Type | Notes |
|---|---|---|
| `method_family` | `analytic/model-based` / `RL-sim2real` / `RL-real` / `imitation-teleop` / `imitation-human-video` / `VLA/foundation` / `hybrid` | The rows of the capability matrix |
| `training_env` | `sim-only` / `real-only` / `sim2real` / `real2sim2real` | |
| `simulator` | `MuJoCo` / `Isaac` / `PyBullet` / `SAPIEN` / `other` / `n/a` | |
| `control_mode` | `position` / `velocity` / `torque` / `impedance` / `hybrid` | Strong hardware-requirement signal |
| `control_freq_hz` | int | Frequently unreported - expect a lot of `unclear` |
| `demo_count` | int | For imitation methods; `n/a` otherwise |

## E. Evaluation

| Field | Type | Notes |
|---|---|---|
| `task_category` | `grasping` / `in-hand-reorientation` / `tool-use` / `bimanual` / `deformable` / `assembly` / `other` | |
| `n_objects_eval` | int | |
| `n_trials` | int | `unclear` is itself a finding |
| `success_rate` | float | Headline number as reported |
| `reports_variance` | yes / no | Seeds / error bars / CIs reported at all |
| `real_hardware_eval` | yes / no | Did the headline claim run on a real robot |

## F. Reproducibility - the core contribution

| Field | Type | Notes |
|---|---|---|
| `code_released` | yes / no / promised-not-found | Check the link actually resolves |
| `data_released` | yes / no / n/a | |
| `cad_bom_released` | yes / no / n/a | `n/a` for commercial hands |
| `sim_model_released` | yes / no / n/a | URDF/MJCF for the hand used |
| `hyperparams_reported` | yes / partial / no | |
| `replicated_by_others` | yes / no / unclear | The hardest and most valuable column. Search forward citations for anyone who *ran* it, not just cited it. Record who, in `replication_note`. |
| `replication_note` | string | |
| `hardware_reproducible_under_5k` | yes / no | Could a lab with $5k reproduce this setup |

## G. Free text

| Field | Notes |
|---|---|
| `hardware_requirement_claim` | One sentence: what hardware property does this method *depend* on, in the authors' own framing or ours? Feeds the capability matrix directly. |
| `notes` | Anything surprising. Contradictions with the emerging story are the most valuable thing you can write here - flag them to the group. |

## Inter-rater agreement (week 2)

All three code the same 20 papers independently. Compute per-column agreement.

- Columns below ~0.6 agreement are **ambiguous, not hard** - rewrite the definition
  and re-pilot. Do not proceed with a column the three of us interpret differently.
- Expect trouble on `backdrivable`, `platform_cost_usd`, and `replicated_by_others`.
  Pre-agree on tie-break rules for those before the pilot.

Report the final agreement number in the paper. It is short, cheap, and it is what
separates this from a listicle.
