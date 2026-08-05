---
hand_name: Ability Hand
manufacturer: PSYONIC Inc
year_introduced: unclear
hand_class: fully-actuated-rigid
n_dof: 6
n_doa: 6
n_fingers: 5
actuation: BLDC-direct
backdrivable: partial (thumb rotator is backdrivable; index/middle/ring/pinky/thumb flexor are non-backdrivable per ICD collision-detection logic)
joint_torque_sensing: none (motor rotor current used as torque proxy via field-oriented control; no dedicated joint torque sensor)
fingertip_force_n: unclear
payload_kg: unclear
mass_g: 490 (conflicting value 470g also reported, see Conflicts)
repeatability_mm: unclear
control_freq_hz: unclear (FOC current loop bandwidth reported as 30-40kHz, but this is motor-level, not a joint/API control frequency; UART default baud 460800, API command timeout 300ms)
comms: I2C / UART / RS485 / BLE / analog (EMG electrodes)
tactile_present: true
tactile_type: resistive
tactile_coverage: fingertip
tactile_taxels: 30 (6 FSR sites per finger x 5 fingers; touch data packed as 12-bit values, 6 sites: index/middle/ring/pinky/thumb each report 6 values per ICD section 3.4.6, though data packing note in the same ICD refers to "30 touch sensor values" streamed)
price_usd: 20000
price_year: unclear
open_cad_bom: false (API/URDF/docs open on GitHub; full mechanical CAD/BOM not published)
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: psyonic-2024-ability-icd
spec_source_keys: psyonic-2024-ability-icd, psyonic-2026-robots-page, humanoidguide-2026-ability-product, shi-2025-adaptive-grasp
notes: PSYONIC sells the Ability Hand in two configurations sharing the same actuation/electronics -- a "Clinical Wrist" prosthetic configuration and a "Bolt Pattern-Research Wrist" configuration for robotics labs (per ICD section 0/5.1). Specs in this record (6 BLDC motors, I2C/UART/RS485/BLE comms, FSR tactile sensing) apply to both, since they share the same hand mechanism/electronics; only the wrist mounting interface differs. The ICD documents hardware "Mk. 9.5" electrical specs and mentions v10 hardware revisions for RS485/torque-mode support, so exact spec versioning should be treated as approximate as of document v1.8 (2024-11-08). Motor torque constant k_tau = 1.49 mNm/A given in ICD; finger gear ratios 649:1 (index/middle/ring/pinky/thumb flexor), 162.45:1 (thumb rotator), from ICD section 3.4.3. FSR force-calibration constants explicitly flagged by PSYONIC as uncalibrated placeholder values (ICD footnote 15).
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Ability Hand | psyonic-2024-ability-icd |
| manufacturer | PSYONIC Inc | psyonic-2024-ability-icd |
| hand_class | fully-actuated-rigid | psyonic-2024-ability-icd (rigid worm-gear/planetary driven digits, no soft/tendon-remote elements described) |
| n_dof | 6 | humanoidguide-2026-ability-product, psyonic-2026-robots-page |
| n_doa | 6 | psyonic-2024-ability-icd (6 BLDC motors, one per digit/joint: index, middle, ring, pinky, thumb flexor, thumb rotator) |
| n_fingers | 5 | psyonic-2026-ability-hand-page, humanoidguide-2026-ability-product |
| actuation | BLDC-direct | psyonic-2024-ability-icd ("6 brushless DC motors"; field-oriented control per motor) |
| backdrivable | partial (thumb rotator only) | psyonic-2024-ability-icd (section 3.2.1 Halt-on-Collision) |
| joint_torque_sensing | none (current-based torque estimate only) | psyonic-2024-ability-icd (section 3.4.5) |
| mass_g | 490 | psyonic-2026-ability-hand-page ("490 grams") |
| mass_g (conflict) | 470 (0.47 kg) | humanoidguide-2026-ability-product |
| comms | I2C / UART / RS485 / BLE / analog | psyonic-2024-ability-icd (sections 1-4) |
| tactile_present | true | psyonic-2024-ability-icd (section 3.4.6) |
| tactile_type | resistive (FSR) | psyonic-2024-ability-icd ("fingertip sensors are FSR based") |
| tactile_coverage | fingertip | psyonic-2024-ability-icd (touch sites located on fingertip/distal phalanx per figure in section 3.4.6) |
| tactile_taxels | 30 | psyonic-2026-robots-page ("30 touch sensor values"); psyonic-2024-ability-icd corroborates 6 sites x 5 digits packing scheme |
| price_usd | 20000 | humanoidguide-2026-ability-product ("$20,000 USD") |
| price_usd (conflict) | 15000-20000 range | sudoremove-2026-ability-hand (per web search summary, not independently WebFetched this session -- see Conflicts) |
| open_cad_bom | false | psyonic-2024-ability-icd / github-psyonicinc-ability-hand-api (API, docs, URDF published; no full mechanical CAD/BOM found in repo) |

## Sources
- `psyonic-2024-ability-icd` — PSYONIC, "ABILITY HAND Interface Control Document," v1.8, dated 2024-11-08. Type: datasheet. URL: https://github.com/psyonicinc/ability-hand-api/blob/master/Documentation/ABILITY-HAND-ICD.pdf (fetched directly as PDF, raw.githubusercontent.com/.../ABILITY-HAND-ICD.pdf resolved via github.com/psyonicinc/ability-hand-api/raw/master/Documentation/ABILITY-HAND-ICD.pdf). Verified: yes.
- `psyonic-2026-robots-page` — PSYONIC, "Robots" product page. Type: product-page. URL: https://www.psyonic.io/robots. Verified: yes (WebFetched, returned electrical/comms specs: 6 BLDC motors, torque/position control, 30 touch sensor values, BLE/I2C/UART/RS485).
- `psyonic-2026-ability-hand-page` — PSYONIC, "Ability Hand" (Humans) product page. Type: product-page. URL: https://www.psyonic.io/ability-hand. Verified: yes (WebFetched, returned 490g weight, 5 fingers, IP64, 32 grip patterns).
- `humanoidguide-2026-ability-product` — Humanoid.guide, "Psyonic Ability Hand – High-Strength Robotic Hand." Type: product-page (third-party aggregator, not manufacturer). URL: https://humanoid.guide/product/ability-hand/. Verified: yes (WebFetched; reported 6 DOF, 5 fingers, 0.47kg, 45.4kg grip strength, $20,000 price, 30 touch sensors).
- `github-psyonicinc-ability-hand-api` — PSYONIC, "ability-hand-api" GitHub repository README. Type: datasheet (developer documentation, links to ICD). URL: https://github.com/psyonicinc/ability-hand-api. Verified: yes.
- `shi-2025-adaptive-grasp` — Shi, Liu, Zeng, Ai, Hong, Su, "Learning Adaptive Dexterous Grasping from Single Demonstrations," arXiv:2503.20208, 2025. Type: individual-paper. URL: https://arxiv.org/abs/2503.20208. Verified: yes (WebFetched; abstract confirms zero-shot transfer of learned policies to real-world PSYONIC Ability Hand, 90% success rate across objects, grasping task).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | "Learning Adaptive Dexterous Grasping from Single Demonstrations" -- trains grasping policy in sim with a trajectory-following reward guided by single human demonstrations, then performs zero-shot sim-to-real transfer to a physical PSYONIC Ability Hand | shi-2025-adaptive-grasp | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "zero-shot transfer of our learned policies to a real-world PSYONIC Ability Hand, with a 90% success rate across objects" (dexterous grasping) | grasping | shi-2025-adaptive-grasp |

## Conflicts noted
1. **Mass**: PSYONIC's own "Ability Hand" product page (`psyonic-2026-ability-hand-page`) states "490 grams." Humanoid.guide (`humanoidguide-2026-ability-product`) states "0.47 kg" (470g). Both are close but not identical; the manufacturer figure (490g) is treated as primary in the frontmatter, with the discrepancy noted.
2. **Grip force**: WebSearch snippets (not independently WebFetched to a resolving page in this session, so not entered as a verified field) reported both "~63 kg grip" and "45.4 kg" grip strength for the hand in different secondary sources (humanoid.guide summary vs. originofbots.com summary). Neither number appears in the manufacturer ICD or the two manufacturer pages actually fetched, so `fingertip_force_n` / grip force was left `unclear` in the frontmatter rather than adjudicating between these two unverified numbers.
3. **Price**: Humanoid.guide states a flat "$20,000 USD" price (recorded in frontmatter as the only WebFetch-verified price). A WebSearch-only (not WebFetched) result also referenced a "$15,000-$20,000" range with a stated future target of "$5,000" for the robotics/research version; this second figure was not independently verified via WebFetch in this session and is noted here rather than recorded as a confirmed field value. `price_year` is `unclear` because no page gave an explicit year for the $20,000 figure.
