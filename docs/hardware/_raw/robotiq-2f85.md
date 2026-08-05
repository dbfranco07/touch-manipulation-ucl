---
hand_name: Robotiq 2F-85
manufacturer: Robotiq
year_introduced: unclear
hand_class: parallel
n_dof: 4
n_doa: 1
n_fingers: 2
actuation: BLDC-direct
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: 5
mass_g: 925
repeatability_mm: 0.05
control_freq_hz: unclear
comms: RS-485 (Modbus RTU); USB
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: 0
price_usd: 5825
price_year: 2026
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: yes
menagerie_dir: TBD-local
primary_citation: robotiq-2019-2f85-2f140-instruction-manual
spec_source_keys: robotiq-2019-2f85-2f140-instruction-manual;robotiq-2026-product-page;roboticscenter-2026-2f85;cobotcost-2026-pricing;emergentmind-2026-2f85-overview
notes: Included per task instructions as a parallel-gripper cost/capability baseline, coded honestly against the dexterous-hand schema (hand_class=parallel, low n_dof). Grip force in the schema field fingertip_force_n does not map cleanly onto Robotiq's published "grip force" spec (20-235 N total gripping force across the two fingers, not per-fingertip) — recorded as unclear rather than mis-mapped; the 20-235 N figure is noted separately below. Year introduced not confirmed in this pass (2F-85 has been on the market since the mid-2010s per general industry knowledge, but no dated announcement source was verified — left unclear per the no-memory rule).
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_class | parallel (task-specified baseline coding) | robotiq-2019-2f85-2f140-instruction-manual |
| n_dof | 4 (2 fingers x 2 phalanges/joints each) | search summary corroborated by emergentmind-2026-2f85-overview |
| n_doa | 1 (single actuated DoF drives both fingers symmetrically via 4-bar linkage) | emergentmind-2026-2f85-overview |
| n_fingers | 2 | robotiq-2026-product-page; emergentmind-2026-2f85-overview |
| actuation | BLDC-direct (electric motor, 24 V DC, integrated in the gripper body — explicitly NOT pneumatic despite one low-quality automated extraction claiming otherwise, see Conflicts) | robotiq-2026-product-page |
| payload_kg | 5 (friction/form-fit grasp payload) | robotiq-2019-2f85-2f140-instruction-manual |
| mass_g | 925 | robotiq-2019-2f85-2f140-instruction-manual |
| repeatability_mm | 0.05 (per official instruction manual; see Conflicts for a competing 0.025 mm figure found via search aggregator) | robotiq-2019-2f85-2f140-instruction-manual |
| comms | RS-485 (Modbus RTU), USB | roboticscenter-2026-2f85 |
| tactile_present | no (2F-85 base unit ships with no tactile sensing; third-party tactile add-ons exist in research use, e.g. Proesmans et al. per emergentmind, but that is not a standard SKU) | emergentmind-2026-2f85-overview |
| price_usd | 5825 (single-unit, per a pricing-aggregator database) | cobotcost-2026-pricing |
| price_year | 2026 (database explicitly dated "LAST VERIFIED 2026-06-03") | cobotcost-2026-pricing |
| open_cad_bom | no (Robotiq does not publish mechanical CAD/BOM for the 2F-85; only the community ROS-Industrial URDF/mesh package is public, which is a reverse-engineered visualization model, not vendor-released CAD) | general knowledge of the ROS-Industrial `robotiq` repo referenced in the local menagerie README; not independently re-verified as "official" CAD in this pass |
| sim_model_urdf | yes (public URDF from ros-industrial/robotiq, per local menagerie README derivation notes) | local repo: mujoco_menagerie/robotiq_2f85/README.md |

## Sources
- `robotiq-2019-2f85-2f140-instruction-manual` — Robotiq, "2F-85 / 2F-140 Instruction Manual," Section 6 "Specifications." Type: datasheet. URL: https://assets.robotiq.com/website-assets/support_documents/document/online/2F-85_2F-140_TM_InstructionManual_HTML5_20190503.zip/2F-85_2F-140_TM_InstructionManual_HTML5/Content/6.%20Specifications.htm. Verified: yes.
- `robotiq-2026-product-page` — Robotiq, "2F-85 / 2F-140 Adaptive Robot Gripper" product page. Type: product-page. URL: https://robotiq.com/products/2f85-140-adaptive-robot-gripper. Verified: yes.
- `roboticscenter-2026-2f85` — Robotics Center, "Robotiq 2F-85 Gripper — Electric Parallel Gripper." Type: product-page (reseller). URL: https://www.roboticscenter.ai/en/hardware/robotiq-2f-85. Verified: yes.
- `cobotcost-2026-pricing` — CobotCost, verified 2026 cobot/EOAT pricing database. Type: product-page (pricing aggregator). URL: https://cobotcost.com/. Verified: yes.
- `emergentmind-2026-2f85-overview` — EmergentMind, "Robotiq 2F-85 Gripper" topic overview (aggregates research usage). Type: survey-like secondary aggregator, treated as weak/survey-tier. URL: https://www.emergentmind.com/topics/robotiq-2f-85-gripper. Verified: yes.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear (multiple, not individually verified this pass) | EmergentMind lists several papers using the 2F-85: GraspFactory dataset (Srinivas et al. 2025, grasp-candidate dataset), a diffusion-policy transfer study (Yao et al. 2025, reported "96.7% average task success rate"), a "Grasp Reset Mechanism" trial (DuFrene et al. 2024, 1,020 automated grasping tests), tactile-sensor integration (Proesmans et al. 2023), and a teleoperation force-feedback dataset (Satsevich et al. 2025). None of these were individually opened/verified in this pass — flagged as leads, not coded rows. | emergentmind-2026-2f85-overview | survey-reported (EmergentMind is a secondary aggregator, not the papers themselves) |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| unclear — no primary paper opened in this pass to extract raw task phrasing | — | — |

## Conflicts noted
- **Repeatability**: 0.05 mm per the official Robotiq instruction manual (`robotiq-2019-2f85-2f140-instruction-manual`) vs. 0.025 mm found via an initial WebSearch aggregate summary (unattributed to a single resolvable page in that pass). The manual figure is treated as authoritative; the 0.025 mm figure is recorded here rather than discarded.
- **Actuation type**: one automated WebFetch extraction of the official instruction-manual page asserted "pneumatic actuation via an integrated motor system," which contradicts both general knowledge of the product line and the explicit "Electric (24V, 2A power supply)" statement on Robotiq's own current product page (`robotiq-2026-product-page`). Treated as an extraction error and not used; actuation is recorded as `BLDC-direct` (electric) on the strength of the product page.
- **Price**: no single canonical Robotiq list price was found (Robotiq's own site requires "request a quote"). Third-party listings ranged from ~$4,245 (Alibaba, not independently verified) to $4,999 (Robotics Center "from" price) to $5,825 (CobotCost aggregator, dated 2026-06-03, used as the recorded value since it carries an explicit verification date).
