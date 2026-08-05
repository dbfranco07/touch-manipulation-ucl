---
hand_name: Wonik Allegro Hand (V4)
manufacturer: Wonik Robotics
year_introduced: 2008
hand_class: fully-actuated-rigid
n_dof: 16
n_doa: 16
n_fingers: 4
actuation: BLDC-direct
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: 5
mass_g: 1080
repeatability_mm: unclear
control_freq_hz: 333
comms: CAN
tactile_present: optional
tactile_type: force-torque-only
tactile_coverage: none
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: wonik-2026-v4productpage
spec_source_keys: wonik-2026-v4productpage;wonik-2026-v5plusproductpage;wevolver-2026-allegrospec;lin-2025-iopreview;qi-2022-hora;handa-2020-dexpilot;qin-2022-onehand
notes: >
  V4 is the version reported in almost all 2019-2023 learning literature
  (rigid 4x4-DoF fully-actuated design, no factory tactile sensing). Wonik has
  since released V5 and V5 Plus, which change the actuation/torque numbers and
  add an optional or standard 360-degree capacitive tactile fingertip sensor —
  recorded separately in field provenance/notes below rather than overwriting
  the V4 row, since the two are functionally distinct products still sold in
  parallel. "Allegro Hand" as commercialized by Wonik Robotics is licensed
  from research/technology originally developed by the Humanoid Robot Hand
  Research Group at the Korea Institute of Industrial Technology (KITECH); no
  standalone academic originating paper was found in two searches, so
  `primary_citation` is the vendor product page.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Wonik Allegro Hand V4 | wonik-2026-v4productpage |
| manufacturer | Wonik Robotics (Seoul, South Korea); underlying hand technology licensed from KITECH's Humanoid Robot Hand Research Group | wonik-2026-v4productpage; wikisearch (copyright notice, not independently fetched — low confidence) |
| year_introduced | 2008 (Wonik Robotics copyright notice on the Allegro Hand wiki reads "Copyright (c) 2008-2020," suggesting commercialization began 2008; not independently confirmed by a fetched primary source — treat with caution) | unclear-low-confidence |
| hand_class | fully-actuated-rigid (16 independently current/torque-controlled joints, no tendon underactuation) | wonik-2026-v4productpage |
| n_dof | 16 (4 fingers x 4 joints each) | wonik-2026-v4productpage; wevolver-2026-allegrospec; lin-2025-iopreview |
| n_doa | 16 (all joints independently actuated — no underactuation reported; n_dof = n_doa for this hand, unlike Shadow) | wonik-2026-v4productpage; lin-2025-iopreview |
| n_fingers | 4 (3 fingers + 1 thumb) | wonik-2026-v4productpage |
| actuation | BLDC-direct (DC motor per joint via 1:369 gear reduction, no tendons) | wonik-2026-v4productpage |
| backdrivable | unclear | wonik-2026-v4productpage |
| joint_torque_sensing | unclear — joints are current-controlled (torque inferred from motor current), no dedicated torque sensor documented | wonik-2026-v4productpage |
| fingertip_force_n | unclear | wonik-2026-v4productpage |
| payload_kg | 5 | wonik-2026-v4productpage; wevolver-2026-allegrospec |
| mass_g | 1080 (1.08 kg total per official V4 product page); Wevolver lists the same 1.08 kg but competing-survey #2 (lin-2025-iopreview) instead reports 900 g — see Conflicts noted | wonik-2026-v4productpage; wevolver-2026-allegrospec |
| repeatability_mm | unclear | wonik-2026-v4productpage |
| control_freq_hz | 333 (CAN bus, official V4 page); V5 Plus raises this to 500 Hz per its own product page | wonik-2026-v4productpage |
| comms | CAN | wonik-2026-v4productpage |
| tactile_present | optional (V4 ships "sensorless" — no factory tactile sensor; virtually all tactile-equipped V4 hands in the literature are third-party retrofits: SynTouch BioTac, XELA uSkin, or custom resistive arrays) | wevolver-2026-allegrospec; handa-2020-dexpilot |
| tactile_type | force-torque-only (V4 stock = none; when retrofitted, type varies by paper — BioTac used in `handa-2020-dexpilot` is force/vibration/temperature multimodal, not capturable in the single-value schema field for the stock hand) | wevolver-2026-allegrospec |
| tactile_coverage | none (stock V4); fingertip when retrofitted (all found retrofits are fingertip-only, e.g. 4x BioTac in `handa-2020-dexpilot`) | wevolver-2026-allegrospec; handa-2020-dexpilot |
| tactile_taxels | unclear (stock has none; retrofit taxel counts vary by paper, e.g. BioTac = 23 signals/sensor x 4 fingertips = 92 in `handa-2020-dexpilot`) | handa-2020-dexpilot |
| price_usd | unclear (no vendor-listed price found via direct fetch; third-party listings cite figures from ~$10,000 (academic) to ~$24,500 depending on configuration/vendor markup, none independently verified as an official quote) | n/a |
| price_year | unclear | n/a |
| open_cad_bom | no | wonik-2026-v4productpage |
| sim_model_mjcf | TBD-local | n/a |
| sim_model_urdf | TBD-local | n/a |
| menagerie_dir | TBD-local | n/a |
| primary_citation | wonik-2026-v4productpage | — |

### V5 / V5 Plus deltas (not the primary row — recorded for completeness per task instructions)
| field | V5 Plus value | source key |
|---|---|---|
| torque | 0.92 Nm / 1.84 Nm stall; 0.23 Nm / 0.46 Nm nominal (vs. V4's 0.70 Nm max) — CONFLICTS with V4, expected since different product | wonik-2026-v5plusproductpage |
| mass_g | 1024 | wonik-2026-v5plusproductpage |
| payload_kg | 15 ("depending on measurement method") vs. V4's 5 kg | wonik-2026-v5plusproductpage |
| control_freq_hz | 500 (CAN) vs. V4's 333 | wonik-2026-v5plusproductpage |
| tactile_present | yes, standard — "360-degree omnidirectional pressure-sensitive tactile sensor" per fingertip | wonik-2026-v5plusproductpage |
| tactile_type | capacitive | wonik-2026-v5plusproductpage |
| tactile_coverage | fingertip | wonik-2026-v5plusproductpage |
| tactile_taxels | unclear (taxel count not published; sensor described only as "360-degree omnidirectional") | wonik-2026-v5plusproductpage |

## Sources
- `wonik-2026-v4productpage` — Wonik Robotics, "Allegro Hand V4" product/spec page. Type: product-page. URL: https://www.allegrohand.com/sub/product/p.php?idx=1 . Verified: yes.
- `wonik-2026-v5plusproductpage` — Wonik Robotics, "Allegro Hand V5 Plus" product/spec page. Type: product-page. URL: https://www.allegrohand.com/sub/product/p.php?idx=4 . Verified: yes.
- `wevolver-2026-allegrospec` — Wevolver, "Allegro Hand" spec sheet (aggregator, independent cross-check). Type: survey (tertiary aggregator, not one of the 7 competing surveys). URL: https://www.wevolver.com/specs/allegro.hand . Verified: yes.
- `lin-2025-iopreview` — "A comprehensive review of dexterous robotic hands: design, implementation, and evaluation," Bioinspir. Biomim., 2025 (competing survey #2). Type: survey. URL: https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1 . Verified: yes. Table 5 lists Wonik Allegro: DoF=16, Actuated DoF=16, mass=900 g (conflicts with vendor's 1080/1024 g — see Conflicts noted).
- `qi-2022-hora` — Qi, Kumar, Malik, Pathak, "In-Hand Object Rotation via Rapid Motor Adaptation," CoRL 2022, arXiv:2210.04887. Type: individual-paper. URL: https://arxiv.org/abs/2210.04887 . Verified: yes (abstract fetched; hand identity confirmed via search-result snippet quoting the paper's own hardware section: "an Allegro Hand from Wonik Robotics").
- `handa-2020-dexpilot` — Handa et al. (NVIDIA), "DexPilot: Vision Based Teleoperation of Dexterous Robotic Hand-Arm System," arXiv:1910.03135, ICRA 2020. Type: individual-paper. URL: https://arxiv.org/abs/1910.03135 (fetched via https://ar5iv.labs.arxiv.org/html/1910.03135). Verified: yes.
- `qin-2022-onehand` — Qin, Su, et al., "From One Hand to Multiple Hands: Imitation Learning for Dexterous Manipulation from Single-Camera Teleoperation," arXiv:2204.12490, RA-L 2022. Type: individual-paper. URL: https://arxiv.org/abs/2204.12490 (fetched via https://ar5iv.labs.arxiv.org/html/2204.12490). Verified: yes.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | HORA: PPO-trained cylinder-rotation policy with an online adaptation module (from proprioception history only, no tactile), trained entirely in simulation, zero-shot deployed to a real Allegro Hand to rotate dozens of novel objects around the z-axis | qi-2022-hora | individual-paper |
| imitation-teleop | DexPilot: vision-based teleoperation (no gloves/wearables — RGB-D fingertip tracking) generating demonstrations on an Allegro Hand + 4x SynTouch BioTac fingertip sensors (23 signals/sensor, 92 total), used to train sensorimotor control policies via imitation learning; hand control at 30 Hz, arm RMP control at 200 Hz | handa-2020-dexpilot | individual-paper |
| imitation-teleop | "From One Hand to Multiple Hands": single-iPad-camera (no VR/gloves) teleoperation at 25 fps generating demonstrations on an Allegro Hand mounted on an XArm-6; PD position control for fingers, 6-DoF velocity control for the arm; proprioception + RGB-D object pose only, no tactile | qin-2022-onehand | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "rotate ... objects with diverse sizes, shapes, and weights" around the z-axis, in-hand | in-hand-reorientation | qi-2022-hora |
| "pick and place" (foam brick, Pringles can, Spam box) | grasping | handa-2020-dexpilot |
| "block stacking" (large/medium/small) | assembly | handa-2020-dexpilot |
| "pouring beads" | other | handa-2020-dexpilot |
| "opening jar" / "container opening" (twist/pull/push) | tool-use | handa-2020-dexpilot |
| "brick gaiting" (in-hand rotation) | in-hand-reorientation | handa-2020-dexpilot |
| "peg-in-hole insertion" (NIST task board) | assembly | handa-2020-dexpilot |
| "Relocate" — pick up object, move to target position | grasping | qin-2022-onehand |
| "Flip" — rotate a mug 90 degrees on a table | in-hand-reorientation | qin-2022-onehand |
| "Open Door" — rotate handle and pull to open | tool-use | qin-2022-onehand |

## Conflicts noted
- **Mass.** Vendor V4 product page and the Wevolver spec aggregator both report **1.08 kg (1080 g)** total mass. The independent competing survey `lin-2025-iopreview` (Table 5) instead reports **900 g**. Both recorded; not resolved. Possibly the survey figure refers to an older Allegro Hand generation (pre-V4) or a hand-only measurement excluding some hardware Wonik includes in its 1.08 kg figure — not confirmed either way.
- **Max joint torque.** The official current V4 product page states **0.70 Nm** max torque; the independent Wevolver aggregator instead lists **0.17 Nm** for "the Allegro Hand" (version unspecified on that page). Both recorded; the vendor figure is treated as more authoritative for V4 specifically, but the discrepancy is unresolved and may reflect Wevolver describing an older hand generation.
- **DoF/DoA convention.** Unlike the Shadow hands, Allegro shows no n_dof vs n_doa conflict across any source found — every source (vendor, Wevolver, `lin-2025-iopreview`) agrees on 16/16.
- **Year introduced.** No source directly and confidently states a launch year; 2008 is inferred only from a copyright-notice range on the Wonik wiki (site unreachable at fetch time, not independently re-verified) and should be treated as low-confidence, not a hard fact.
- **Menagerie model generation (added 2026-08-06, during the 25-hand expansion).** This
  stub left `menagerie_dir` as `TBD-local`. Reading
  `mujoco_menagerie/wonik_allegro/README.md` directly from this repository's checkout
  settles it, and not in this row's favour: the file is titled **"Allegro Hand V3
  Description (MJCF)"**. The Menagerie model is a **V3**, so neither this V4 row nor the
  new V5 row can claim that directory. `hands.csv` now records
  `menagerie_dir: wonik_allegro [conflict]` and `sim_model_mjcf: yes [conflict]` here
  rather than reassigning it, and the V5 row records `none`.
  Consequence for `docs/survey/sim_fidelity.csv`: the Allegro fidelity comparison has been
  matching **V4 datasheet specifications against a V3 model**, so any discrepancy it
  reports cannot currently be attributed to modelling error rather than a genuine
  generational hardware difference. Source key: `menagerie-wonik-allegro-readme`.
