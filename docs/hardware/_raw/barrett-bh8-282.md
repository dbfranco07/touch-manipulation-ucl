---
hand_name: BarrettHand BH8-282
manufacturer: Barrett Technology, Inc.
year_introduced: unclear
hand_class: underactuated
n_dof: 8
n_doa: 4
n_fingers: 3
actuation: servo
backdrivable: no
joint_torque_sensing: yes
fingertip_force_n: unclear
payload_kg: 6.0
mass_g: 980
repeatability_mm: unclear
control_freq_hz: unclear
comms: CAN, RS-232 (USB adapters provided)
tactile_present: yes
tactile_type: capacitive
tactile_coverage: full-hand
tactile_taxels: 96
price_usd: unclear
price_year: unclear
open_cad_bom: unclear
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: townsend-2000-barretthand
spec_source_keys: [barrett-2013-bh8-282-datasheet, barrett-2026-barretthand-product-page, townsend-2000-barretthand, chen-2025-benchmarking-multiobject, roscomponents-2025-bh8-282-price, robosklep-2025-bh8-282]
notes: |
  Motor type is officially "Brushless Electric" (4 self-contained brushless
  motors housed in the hand base driving a proprietary underactuated
  transmission); the controlled vocabulary term "servo" was chosen as the
  closest fit since the datasheet does not describe the transmission as
  tendon-remote, pneumatic, or SEA, and does not claim direct-drive at each
  joint. Verify against a mechanism-level source before treating "servo" as
  final.
  The classic reference paper (Townsend, 2000, Industrial Robot) describes
  the sibling model BH8-250, not BH8-282 specifically, but documents the same
  underlying "eight-axis" BH8-series underactuated architecture, kinematics,
  and control philosophy, so it is used as primary_citation for the design
  lineage. It was not independently re-verified for BH8-282-specific numbers.
  Tactile sensing (P/N B4335, 96 active capacitive cells: palm + finger +
  fingertip pads) and fingertip torque sensors (P/N B0106, metal foil strain
  gage, 1 per finger) are optional add-ons, not standard on the base BH8-282.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | BarrettHand BH8-282 | barrett-2013-bh8-282-datasheet |
| manufacturer | Barrett Technology, Inc. | barrett-2013-bh8-282-datasheet |
| hand_class | underactuated ("Intelligent Underactuation") | barrett-2013-bh8-282-datasheet |
| n_dof | 8 ("Total hand axes: 8") | barrett-2013-bh8-282-datasheet |
| n_doa | 4 ("Total hand motors: 4") | barrett-2013-bh8-282-datasheet |
| n_fingers | 3 (1 fixed, 2 rotatable) | barrett-2013-bh8-282-datasheet |
| actuation | Brushless Electric motors, self-contained | barrett-2013-bh8-282-datasheet |
| backdrivable | no ("Failsafe, non-backdrivable fingers") | barrett-2013-bh8-282-datasheet |
| joint_torque_sensing | yes, optional (Fingertip Torque Sensors P/N B0106, ±1 N·m, 0.04 N·m resolution) | barrett-2013-bh8-282-datasheet |
| payload_kg | 6.0 kg | barrett-2013-bh8-282-datasheet |
| mass_g | 980 g | barrett-2013-bh8-282-datasheet |
| comms | CAN, RS-232 (USB adapters provided) | barrett-2013-bh8-282-datasheet |
| tactile_present | yes, optional (BarrettHand with Tactile Sensors P/N B4335) | barrett-2013-bh8-282-datasheet |
| tactile_type | capacitive (24 capacitive cells per sensor pad) | barrett-2013-bh8-282-datasheet |
| tactile_coverage | full-hand (palm + finger + fingertip pads with distinct resolutions) | barrett-2013-bh8-282-datasheet |
| tactile_taxels | 96 active cells | barrett-2013-bh8-282-datasheet |
| n_fingers, n_doa (independent confirmation) | "three fingers and four DoFs...tactile sensors on the fingertips and palm" (Barrett hand mounted on UR5e arm) | chen-2025-benchmarking-multiobject |
| price (EUR, not USD; not entered into price_usd field) | EUR 38,000 base model, 2025 vendor listing (reseller, not manufacturer) | roscomponents-2025-bh8-282-price |
| mass_g (conflicting reseller listing) | 1.18 kg listed | robosklep-2025-bh8-282 |
| primary_citation details | Townsend, W. "The BarrettHand grasper – programmably flexible part handling and assembly", Industrial Robot, Vol 27(3), pp.181-188, 2000, describes sibling model BH8-250 | townsend-2000-barretthand |

## Sources
- `barrett-2013-bh8-282-datasheet` — Barrett Technology, Inc., "BH8-282" datasheet (doc code Hand-10.2013, ©2013 Barrett Technology, Inc.). Type: datasheet. URL: https://web.barrett.com/files/BH8-282_Datasheet.pdf. Verified: yes (fetched and read as PDF directly).
- `barrett-2026-barretthand-product-page` — Barrett Technology, "BarrettHand | Dexterous 3-Finger Robotic Gripper for Research". Type: product-page. URL: https://barrett.com/barretthand. Verified: yes (confirms manufacturer name "Barrett Technology, LLC", 980 g weight, 8-axis, 3-finger, CAN/RS-232 comms; no payload/price on the page itself).
- `townsend-2000-barretthand` — Townsend, W.T. (2000). "The BarrettHand grasper – programmably flexible part handling and assembly". Industrial Robot: An International Journal, 27(3), 181–188. DOI: 10.1108/01439910010371597. Type: individual-paper. URL: https://emerald.com/insight/content/doi/10.1108/01439910010371597/full/html. Verified: yes (fetched; confirms authorship, venue, year, and that the described model is BH8-250, an eight-axis underactuated grasper in the same BH8 family as BH8-282).
- `chen-2025-benchmarking-multiobject` — Chen, T., Frumento, R., Pagnanelli, G., Cei, G., Keth, V., Gafarov, S., Gong, J., Ye, Z., Baracca, M., D'Avella, S., Bianchi, M., Sun, Y. (2025). "Benchmarking Multi-Object Grasping". arXiv:2503.20820. Type: individual-paper. URL: https://arxiv.org/html/2503.20820v1. Verified: yes (fetched; confirms use of a Barrett Hand mounted on a UR5e arm, "three fingers and four DoFs", tactile sensors on fingertips and palm, used in object-picking/transfer grasp benchmark protocols).
- `iop-2025-dexterous-review` — comprehensive review of dexterous robotic hands (IOP Bioinspiration & Biomimetics, 2025). Type: survey. URL: https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1. Verified: yes (fetched; searched full text — no mention of "Barrett Hand" or "BH8-282" found in this survey, so it could not be used as a corroborating source).
- `roscomponents-2025-bh8-282-price` — ROS Components, "BH8-282" product listing. Type: product-page. URL: https://www.roscomponents.com/product/barrett-bh8-282/. Verified: yes (fetched; lists price EUR 38,000, weight 0.98 kg, payload 6 kg, 8 hand axes, 3 fingers — consistent with manufacturer datasheet except currency is EUR not USD, so not entered into price_usd per instructions).
- `robosklep-2025-bh8-282` — Robosklep, "Barrett BH8-282 robotic hand" product listing. Type: product-page. URL: https://robosklep.com/en/robotic-arms/125-barrett-bh8-282-robotic-hand.html. Verified: yes (fetched; price shown as placeholder "0 €" / contact for pricing, so not usable for price field; lists weight 1.18 kg, conflicting with the 0.98 kg (980 g) figure from the manufacturer datasheet and from ROS Components).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real / other (unspecified benchmark grasp-selection method, not clearly RL or analytic from the fetched excerpt) | Barrett Hand mounted on UR5e evaluated on multi-object grasping/transfer protocols (OPO, APT) across simulated and real environments; compared against human performance | chen-2025-benchmarking-multiobject | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "Grasping 2-4 objects in single attempts" (OPO protocol) | grasping | chen-2025-benchmarking-multiobject |
| "Picking and transferring 5-10 objects across multiple rounds" (APT protocol) | grasping | chen-2025-benchmarking-multiobject |

## Conflicts noted
- **n_dof / n_doa terminology**: The manufacturer datasheet (`barrett-2013-bh8-282-datasheet`) reports "Total hand axes: 8" and "Total hand motors: 4" (i.e., 8 joints/DoF driven by 4 actuated DoA via underactuation). The independent research paper (`chen-2025-benchmarking-multiobject`) instead states the hand "has three fingers and four DoFs" — using "DoF" to mean actuated degrees of freedom (equivalent to the datasheet's DoA=4), not total joint count. Both values (8 vs 4) are recorded; the discrepancy is terminological (DoF-as-total-axes vs DoF-as-actuated-freedoms) rather than a factual disagreement about the hardware.
- **mass_g**: Manufacturer datasheet and ROS Components both state 980 g (`barrett-2013-bh8-282-datasheet`, `roscomponents-2025-bh8-282-price`), but Robosklep's listing states 1.18 kg (`robosklep-2025-bh8-282`). Recorded 980 g in frontmatter as it is corroborated by two independent listings including the manufacturer source; the 1.18 kg figure is flagged here as unresolved (possibly includes packaging, a different variant, or a data-entry error on the reseller site).
- **Model variant for primary literature citation**: The most-cited BarrettHand paper (`townsend-2000-barretthand`) describes model BH8-250, not BH8-282. Both are eight-axis BH8-series hands per the manufacturer's naming convention, but no source found in this session confirms whether BH8-250 and BH8-282 are mechanically identical, differ only in end-effector/finger-pad options, or differ more substantially. Treat specs sourced from the Townsend paper (none used directly in this stub) as design-lineage evidence only, not BH8-282-specific confirmation.
- **Price currency**: Only a EUR price (€38,000, `roscomponents-2025-bh8-282-price`) was found; no USD price was found in this session, so `price_usd` and `price_year` are left `unclear` per instructions rather than converting currency.
