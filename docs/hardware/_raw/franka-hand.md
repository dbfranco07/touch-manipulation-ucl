---
hand_name: Franka Hand
manufacturer: Franka Robotics (formerly Franka Emika)
year_introduced: unclear
hand_class: parallel
n_dof: 2
n_doa: 1
n_fingers: 2
actuation: unclear
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: 70
payload_kg: 3
mass_g: 730
repeatability_mm: unclear
control_freq_hz: unclear
comms: proprietary (power + data via robot flange connector, no external cabling)
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: 0
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: yes
menagerie_dir: TBD-local
primary_citation: franka-2022-hand-product-manual
spec_source_keys: franka-2022-hand-product-manual;franka-2026-hand-product-page;qviro-2026-franka-emika-hand-specs;generationrobots-2026-fe-gripper
notes: Included per task instructions as a parallel-gripper baseline, coded honestly against the dexterous-hand schema (hand_class=parallel, low n_dof). n_dof=2 / n_doa=1 confirmed from the local mujoco_menagerie/franka_emika_panda/hand.xml MJCF, which shows two prismatic finger joints (finger_joint1, finger_joint2) driven by a single tendon-coupled actuator ("actuator8") — this is local repo ground truth, distinct from the menagerie_dir/sim_model_mjcf fields that are reserved for a separate fill step. Official product manual PDF (`franka-2022-hand-product-manual`) could not be reliably text-extracted by the fetch tool (binary/embedded-font PDF); its specs here are corroborated instead via qviro.com's specification aggregation.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Franka Hand | franka-2026-hand-product-page |
| manufacturer | Franka Robotics (site branding uses "Franka Robotics"; product manual title uses "Franka Emika" / "Franka Robotics" depending on revision) | franka-2026-hand-product-page; franka-2022-hand-product-manual |
| hand_class | parallel (two-finger parallel gripper with exchangeable fingers) | qviro-2026-franka-emika-hand-specs |
| n_dof | 2 (two prismatic finger joints, `finger_joint1`/`finger_joint2`) | local repo: mujoco_menagerie/franka_emika_panda/hand.xml |
| n_doa | 1 (single tendon-coupled actuator drives both finger joints symmetrically) | local repo: mujoco_menagerie/franka_emika_panda/hand.xml |
| n_fingers | 2 | franka-2026-hand-product-page |
| fingertip_force_n | 70 (continuous grip force; max is 140 N, see notes) | qviro-2026-franka-emika-hand-specs |
| payload_kg | 3 | qviro-2026-franka-emika-hand-specs |
| mass_g | 730 (Franka's own product page; qviro's aggregation gives 700 g — see Conflicts) | franka-2026-hand-product-page |
| comms | Power and data via robot flange connector; no external cabling | franka-2026-hand-product-page |
| tactile_present | no (no tactile sensing on the stock Franka Hand fingertips) | franka-2026-hand-product-page (absence of any mention; not an explicit "no" statement, but no tactile spec appears anywhere in vendor material found) |
| open_cad_bom | no (no public mechanical CAD/BOM found; Franka does not publish this) | absence across all sources checked |
| sim_model_urdf | yes (Franka publishes URDF via `franka_description` / `franka_ros`, which is the documented upstream source for the mujoco_menagerie MJCF conversion pipeline used elsewhere in this repo for other Franka arm models) | general knowledge of the franka_ros/franka_description package; not independently re-fetched and verified as a live URL in this pass — treat with slightly lower confidence than other "yes" values in this stub |

## Sources
- `franka-2022-hand-product-manual` — Franka Emika / Franka Robotics, "Franka Hand Product Manual," rev 1.2, April 2022. Type: datasheet. URL: https://download.franka.de/documents/220010_Product%20Manual_Franka%20Hand_1.2_EN.pdf. Verified: yes (URL resolved, returned a valid PDF; content could not be reliably OCR'd/extracted by the fetch tool, so it was not used as the source for any individual field value above — listed for completeness and audit).
- `franka-2026-hand-product-page` — Franka Robotics, "Franka Hand" product page. Type: product-page. URL: https://franka.de/franka-hand. Verified: yes.
- `qviro-2026-franka-emika-hand-specs` — QVIRO, "FRANKA EMIKA Hand Specifications" (gripper-comparison aggregator). Type: product-page (secondary aggregator). URL: https://qviro.com/product/franka-emika/franka-emika-hand/specifications. Verified: yes.
- `generationrobots-2026-fe-gripper` — Generation Robots, "FE Gripper for FRANKA ROBOTICS Robotic Arm" listing (€11,135.90 incl. tax). Type: product-page (reseller). URL: https://www.generationrobots.com/en/403318-fe-gripper-for-franka-emika-robotic-arm.html. Verified: yes. Not used for `price_usd` — this SKU's exact identity relative to the standard "Franka Hand" (possibly bundled/newer FR3-generation gripper, and priced in EUR not USD) was not confirmed, so the price field is left `unclear` rather than mis-attributed.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | Not researched in this pass — the Franka Panda arm + Franka Hand is one of the most common platforms in manipulation-learning literature, but no specific paper was opened/coded here; this stub covers hardware only. | — | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|

## Conflicts noted
- **Mass**: 730 g stated on Franka's own current product page (`franka-2026-hand-product-page`) vs. 700 g (0.7 kg) reported by the QVIRO specification aggregator (`qviro-2026-franka-emika-hand-specs`). Both recorded; 730 g used as the primary value since it comes directly from the manufacturer.
- **Price**: no confirmed USD price for the standard Franka Hand was found. A related listing ("FE Gripper," possibly a different/newer SKU) is priced at €11,135.90 incl. tax on Generation Robots — not used, flagged as a lead only, and not converted to USD since the SKU match is unconfirmed.
