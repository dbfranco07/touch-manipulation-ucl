---
hand_name: Inspire Robots RH56 series (RH56DFX / RH56BFX)
manufacturer: Beijing Inspire-Robots Technology Co., Ltd. (因时机器人)
year_introduced: unclear
hand_class: underactuated
n_dof: 6
n_doa: 6
n_fingers: 5
actuation: servo
backdrivable: no (power-off self-locking; holds position without continuous power)
joint_torque_sensing: unclear (hand reports per-DOF fingertip/gripping force via 6 built-in force sensors, not dedicated joint-torque sensors)
fingertip_force_n: RH56DFX — 10 N (four fingers), 15 N (thumb); RH56BFX — 4 N (four fingers), 6 N (thumb)
payload_kg: unclear
mass_g: 540 (reported identically for both DFX and BFX variants — see Conflicts)
repeatability_mm: 0.2
control_freq_hz: 163 (sensor/command loop rate, measured independently on RH56DFX; not a vendor-stated control frequency)
comms: RS485 (default, 115200 bps, MODBUS-compatible register protocol); RS232 and CAN available as customized interfaces
tactile_present: yes
tactile_type: force-torque-only
tactile_coverage: fingertip
tactile_taxels: 6 (one built-in force sensor per DOF/finger channel; not a distributed tactile array — cf. the separate RH56H1 variant, which has 260 tactile points and is NOT covered by this stub)
price_usd: unclear (reseller price range $4,500-$6,500 USD seen, varies by configuration; not a single confirmed number, treated as unclear per instructions)
price_year: unclear
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: inspire-2024-rh56-manual
spec_source_keys: inspire-2024-rh56-manual; knoxlabs-2026-rh56dfx; knoxlabs-2026-rh56bfx; tan-2026-rh56dfx-characterization; deng-2025-imitation-survey
notes: "RH56 series is a linkage-driven, underactuated dexterous hand: 6 linear servo actuators drive a total of 12 coupled joints across 5 fingers (thumb has 2 actuated DOF for yaw/pitch; index/middle/ring/pinky share the remaining DOF via coupled linkages, per tan-2026-rh56dfx-characterization). Vendor manual (inspire-2024-rh56-manual) explicitly labels 'Degree of freedom (DOF): 6' and 'Total number of joints: 12' as separate figures; this stub follows the vendor's own DOF=6 labeling for n_dof/n_doa and records the 12-joint figure here rather than in the frontmatter DOF field. DFX variant is optimized for gripping force (10N/15N); BFX variant is optimized for speed (570 deg/s peak four-finger flexion, per knoxlabs-2026-rh56bfx) at lower force (4N/6N). No open CAD/BOM found. Independent academic source: Tan, Xie & Correll (Univ. of Colorado Boulder), arXiv:2603.08988 (Mar 2026), characterizes the RH56DFX specifically — hardware force calibration, latency (66 ms command-to-sensor), force-limit overshoot at high speed, a sim2real MuJoCo model, and a hybrid speed-force grasp controller; this is used as the independent-paper corroboration required by the research protocol. The RH56 is also cited (design-precedent only, no specs) in the imitation-learning survey deng-2025-imitation-survey as an example of a linkage-driven anthropomorphic hand."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Inspire Robots RH56 series (RH56DFX / RH56BFX) | inspire-2024-rh56-manual |
| manufacturer | Beijing Inspire-Robots Technology Co., Ltd. | inspire-2024-rh56-manual |
| hand_class | underactuated (6 actuators drive 12 coupled joints via linkages) | inspire-2024-rh56-manual; tan-2026-rh56dfx-characterization |
| n_dof | 6 (vendor's own "Degree of freedom (DOF)" label) | inspire-2024-rh56-manual |
| n_doa | 6 (six linear servo actuators, one per DOF) | inspire-2024-rh56-manual |
| n_fingers | 5 (thumb + 4 fingers) | inspire-2024-rh56-manual; knoxlabs-2026-rh56dfx |
| actuation | servo (6x micro linear servo actuator, integrated in-hand) | inspire-2024-rh56-manual; knoxlabs-2026-rh56dfx |
| backdrivable | no — power-off self-locking holds position without continuous power | knoxlabs-2026-rh56bfx |
| fingertip_force_n | DF: 10 N (four fingers) / 15 N (thumb); BF: 4 N (four fingers) / 6 N (thumb) | inspire-2024-rh56-manual |
| mass_g | 540 g | knoxlabs-2026-rh56dfx; knoxlabs-2026-rh56bfx |
| repeatability_mm | 0.2 mm (repeated fingertip positioning accuracy) | inspire-2024-rh56-manual |
| control_freq_hz | 163 Hz (measured sensor/command rate) | tan-2026-rh56dfx-characterization |
| comms | RS485 default (115200 bps); RS232/CAN customized | inspire-2024-rh56-manual; knoxlabs-2026-rh56dfx |
| tactile_present | yes (6 built-in force/pressure sensors, resolution 0.5 N) | inspire-2024-rh56-manual |
| tactile_type | force-torque-only | inspire-2024-rh56-manual |
| tactile_coverage | fingertip | inspire-2024-rh56-manual |
| tactile_taxels | 6 (one force sensor per DOF) | inspire-2024-rh56-manual |
| price_usd | unclear — reseller listing showed a $4,500-$6,500 range, not a single confirmed figure | knoxlabs-2026-rh56dfx; knoxlabs-2026-rh56bfx |
| open_cad_bom | no evidence of open CAD/BOM found in any fetched source | (absence noted, not a positive source) |

## Sources
- `inspire-2024-rh56-manual` — Beijing Inspire-Robots Technology Co., Ltd., "The Dexterous Hand RH56 Series User Manual," ID PRJ-02-TS-U-001, V1.0.9, January 2024. Type: datasheet. URL: https://en.inspire-robots.com/wp-content/uploads/2024/02/INSPIRE-ROBOTS-THE-DEXTEROUS-HAND-RH56-SERIES-USER-MANUAL.pdf. Verified: yes (downloaded and text-extracted directly; performance-parameters table read verbatim).
- `inspire-2026-rh56dfx-productpage` — Inspire Robots, "The Dexterous Hands RH56DFX series" product page. Type: product-page. URL: https://en.inspire-robots.com/product/rh56dfx. Verified: yes (fetched — confirmed manufacturer identity and product family; detailed specs on this page are embedded as images and were not machine-readable).
- `inspire-2026-rh56bfx-productpage` — Inspire Robots, "The Dexterous Hands RH56BFX series" product page. Type: product-page. URL: https://en.inspire-robots.com/product/rh56bfx. Verified: yes (fetched — same limitation, specs in images).
- `knoxlabs-2026-rh56dfx` — Knox Labs, "Inspire Robots RH56DFX Dexterous Hand — High-Force 5-Finger Robotic Hand" (reseller product listing). Type: product-page. URL: https://www.knoxlabs.com/products/inspire-robots-rh56dfx-dexterous-hand. Verified: yes (fetched, transcribed spec table incl. force, weight, repeatability, price range, comms).
- `knoxlabs-2026-rh56bfx` — Knox Labs, "Inspire Robots RH56BFX Dexterous Hand — 570 deg/s High-Speed 5-Finger Robotic Hand" (reseller product listing). Type: product-page. URL: https://www.knoxlabs.com/products/inspire-robots-rh56bfx-dexterous-hand. Verified: yes (fetched, transcribed spec table incl. force, weight, speed, price range).
- `tan-2026-rh56dfx-characterization` — Xuan Tan, William Xie, Nikolaus Correll (University of Colorado Boulder), "Characterization, Analytical Planning, and Hybrid Force Control for the Inspire RH56DFX Hand," arXiv:2603.08988v1 [cs.RO], March 2026. Type: individual-paper. URL: https://arxiv.org/html/2603.08988v1 (abstract page https://arxiv.org/abs/2603.08988). Verified: yes (fetched full HTML text; DOF, finger/actuation description, control loop rate, latency, force overshoot, and task results read directly).
- `deng-2025-imitation-survey` — "Dexterous Manipulation through Imitation Learning: A Survey," arXiv:2504.03515v5. Type: survey. URL: https://arxiv.org/html/2504.03515v5. Verified: yes (fetched; located the single sentence citing INSPIRE-ROBOTS RH56 as a linkage-driven-approach design example, Section IV-B2, no specs given).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| analytic/model-based | Sim2real-validated MuJoCo model used for analytical, width-parameterized antipodal grasp planning with force-closure visualization on the RH56DFX | tan-2026-rh56dfx-characterization | individual-paper |
| hybrid | Hybrid closed-loop speed-force grasp controller (velocity-switching policy: fast in free-space, slow at contact, with intrinsic finger-force release thresholds) combining hardware-characterized force calibration with the analytical planner | tan-2026-rh56dfx-characterization | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| peg-in-hole insertion (65% success) | assembly | tan-2026-rh56dfx-characterization |
| grasping trials across diverse objects / 15 diverse items (87% success, 300 grasps tested) | grasping | tan-2026-rh56dfx-characterization |

## Conflicts noted
- **Mass**: `knoxlabs-2026-rh56dfx` and `knoxlabs-2026-rh56bfx` both report exactly **540 g**, despite the DFX (force-optimized) and BFX (speed-optimized) variants having different fingertip force specs and internal actuator tuning. This identical figure across two mechanically-differentiated variants was not independently corroborated by a second source (the vendor manual's performance table does not list mass) and may reflect a shared reseller template rather than two independently measured values — flagged as uncertain rather than resolved.
- **Fingertip force by variant**: not a disagreement but a genuine variant split, recorded both ways per the vendor manual (`inspire-2024-rh56-manual`) — RH56DFX: 10 N (four fingers) / 15 N (thumb); RH56BFX: 4 N (four fingers) / 6 N (thumb). Both values confirmed identically by the independent reseller pages (`knoxlabs-2026-rh56dfx`, `knoxlabs-2026-rh56bfx`).
- **Force overshoot magnitude**: one WebFetch extraction of `tan-2026-rh56dfx-characterization` returned "16-18% force limit overshoot at high speed" and a second extraction of the same source returned "+1618%" for the same figure — almost certainly a formatting/parsing artifact of the fetch tool (16-18% misread/concatenated as "1618%") rather than a real source disagreement. The 16-18% reading is used in this stub as the more plausible figure; not verified against the original PDF/LaTeX source, so noted here rather than silently corrected.
- **DOF vs. joint count**: not a conflict but worth flagging — the vendor manual states both "Degree of freedom (DOF): 6" and "Total number of joints: 12" in the same table (inspire-2024-rh56-manual), and the independent paper (tan-2026-rh56dfx-characterization) separately describes "six actuated DOFs" across a 5-finger, thumb-2-DoF-plus-coupled-fingers linkage layout consistent with 12 total joints. No numeric disagreement between sources, but the DOF/DOA/joint-count terminology is easy to conflate and is recorded explicitly here.
- **year_introduced**: not found in any fetched source. The earliest dated primary document located is the January 2024 user manual (`inspire-2024-rh56-manual`, V1.0.9), but a user-manual publication/revision date is not evidence of the product's original launch year, so `year_introduced` is recorded as `unclear` rather than inferred from this date.
