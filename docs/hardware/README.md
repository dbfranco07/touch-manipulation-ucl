# Hardware reference: dexterous hands

Per-hand hardware reference for the survey. Feeds three week-5 deliverables that cannot be
built without it: the capability-requirement matrix, the cost-capability frontier, and the
datasheet side of the MuJoCo sim-fidelity audit.

`docs/survey/sim_fidelity.csv` describes **MuJoCo models**. This directory describes
**physical hands**. Comparing the two is the point.

## Files

| File | What it is |
|---|---|
| `hands.csv` | Master, machine-readable. One row per hand. |
| `hardware-comparison.md` | Rendered spec table + coverage statistics |
| `learning-methods.md` | hand x `method_family` matrix, cited |
| `tasks.md` | hand x `task_category` matrix + raw task lists |
| `sources.md` | Numbered bibliography. Every cell keys into this. |
| `glossary.md` | Definitions for the technical vocabulary used by every file above |
| `_raw/<slug>.md` | Per-hand research stub. The audit trail — kept, not deleted. |

## The two rules

1. **Every non-identifier cell is either a value backed by a source key listed in
   `spec_source_keys`, or the literal string `unclear`.** Blank cells are a bug. Values
   recalled from memory rather than read from a source are the failure mode this whole
   directory exists to prevent.
2. **Never resolve a conflict silently.** If a survey and the originating paper disagree
   on a number, record both, with both keys, in the stub's `## Conflicts noted` section.

`unclear` is a finding, not a gap. "N of 14 hands do not publish fingertip force" is a
publishable sentence. A fully populated table would be evidence of fabrication.

## Columns

Vocabularies marked **(schema)** are taken verbatim from `../survey/coding-schema.md`.
Do not coin new values — rows must merge into the main coded database later.

### Identification

| Field | Type | Notes |
|---|---|---|
| `hand_name` | string | Canonical name, e.g. `LEAP Hand`, `Wonik Allegro` |
| `manufacturer` | string | Company or originating lab |
| `year_introduced` | int | Year of the primary paper or product release |
| `hand_class` | **(schema)** | `parallel` / `underactuated` / `fully-actuated-rigid` / `tendon-driven` / `soft` / `hybrid` |
| `availability` | `open-source` / `research-product` / `humanoid-integrated` / `unclear` | How you would obtain the hand. See below. |

`availability` is **not** in `../survey/coding-schema.md` — it is local to this directory,
added when the table expanded to cover humanoid-integrated hands. It exists because
`price_usd` alone cannot distinguish "the vendor won't quote a price" from "this hand is
not sold at all," and the cost-capability frontier must not silently plot the two the same
way.

| Value | Meaning |
|---|---|
| `open-source` | CAD/BOM public; a lab can build one (LEAP, ORCA, RUKA, DexHand, Aero Hand) |
| `research-product` | Purchasable as a hand, possibly quote-only (Shadow, Allegro, Schunk, Inspire, Sharpa) |
| `humanoid-integrated` | Exists only as a subsystem of a humanoid, not separately sold (Optimus Gen 3, Figure 03, NEO) |
| `unclear` | Cannot be settled from the sources cited in that row |

The `humanoid-integrated` rows are the least documented in the table by a wide margin, and
that is a finding rather than a defect in the research: the most publicized hands in the
field publish the least verifiable hardware specification.

### Kinematics and actuation

| Field | Type | Notes |
|---|---|---|
| `n_dof` | int | Kinematic DoF of the *physical* hand |
| `n_doa` | int | Actuated DoF. `n_dof != n_doa` is the underactuation signal. |
| `n_fingers` | int | Count the thumb |
| `actuation` | **(schema)** | `servo` / `BLDC-direct` / `tendon-remote` / `pneumatic` / `SEA` / `other` |
| `backdrivable` | yes / no / unclear | Key discriminator for contact-rich policies |
| `joint_torque_sensing` | yes / no / unclear | |

### Performance

| Field | Type | Notes |
|---|---|---|
| `fingertip_force_n` | float | Newtons at the fingertip, as published |
| `payload_kg` | float | Rated grasp payload |
| `mass_g` | int | Hand only, excluding arm and external actuator packs unless stated |
| `repeatability_mm` | float | Rarely published — expect `unclear` |
| `control_freq_hz` | int | Max commanded rate |
| `comms` | string | e.g. `EtherCAT`, `CAN`, `USB`, `RS-485` |

### Sensing

| Field | Type | Notes |
|---|---|---|
| `tactile_present` | yes / no / optional | `optional` = available as an add-on SKU, not standard |
| `tactile_type` | **(schema)** | `vision-based` / `resistive` / `capacitive` / `barometric` / `magnetic` / `force-torque-only` / `none` |
| `tactile_coverage` | **(schema)** | `fingertip` / `fingertip+phalanx` / `full-hand` / `none` |
| `tactile_taxels` | int | Total channels; image resolution for vision-based |

### Cost and openness

| Field | Type | Notes |
|---|---|---|
| `price_usd` | int | Hand only. **Never estimate.** Quote-only vendors get `unclear`. |
| `price_year` | int | Mandatory whenever `price_usd` is set. A 2019 price and a 2026 price are not comparable, and the cost-capability frontier depends on this. |
| `open_cad_bom` | yes / no / partial | Are mechanical files public |
| `sim_model_mjcf` | yes / no | MuJoCo model exists publicly |
| `sim_model_urdf` | yes / no | |
| `menagerie_dir` | string | Directory in `mujoco_menagerie/`, or `none`. Local ground truth — filled from the repo, not the web. |

### Provenance

| Field | Type | Notes |
|---|---|---|
| `primary_citation` | key | The originating paper or the manufacturer datasheet |
| `spec_source_keys` | key list | Every source used for any cell in this row, `;`-separated |
| `notes` | string | Conflicts, caveats, scope limits |

## Source keys

Format `surname-year-keyword`, matching the `id` convention in `../survey/coding-schema.md`
§A. Manufacturer sources use `vendor-year-keyword` (e.g. `shadow-2024-datasheet`).

Every entry in `sources.md` is tagged with its type, because source type is how you weigh
trust:

| Tag | Meaning |
|---|---|
| `individual-paper` | A specific paper, read directly |
| `survey` | A survey's summary of someone else's work — weaker; may propagate errors |
| `datasheet` | Manufacturer spec sheet or manual |
| `product-page` | Vendor web page. Prices here are volatile; always record `price_year`. |

Where a fact is supported by both an individual paper and a survey, cite **both** — that
agreement is itself evidence, and the disagreements are what we want to surface.

## Learning methods and tasks

`method_family` values are the **(schema)** §D vocabulary: `analytic/model-based`,
`RL-sim2real`, `RL-real`, `imitation-teleop`, `imitation-human-video`, `VLA/foundation`,
`hybrid`.

`task_category` values are the **(schema)** §E vocabulary: `grasping`,
`in-hand-reorientation`, `tool-use`, `bimanual`, `deformable`, `assembly`, `other`.

Task rows keep **both** the raw task phrase as the paper worded it and the assigned
category, so the grouping can be audited rather than taken on faith.
