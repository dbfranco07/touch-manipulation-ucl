---
hand_name: Shadow DEX-EE
manufacturer: Shadow Robot Company (developed in collaboration with Google DeepMind)
year_introduced: 2024
hand_class: tendon-driven
n_dof: 12
n_doa: 12
n_fingers: 3
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: yes
fingertip_force_n: 8
payload_kg: unclear
mass_g: 4100
repeatability_mm: unclear
control_freq_hz: 1000
comms: EtherCAT
tactile_present: yes
tactile_type: vision-based
tactile_coverage: fingertip+phalanx
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: shadow-2024-dexeedatasheet
spec_source_keys: shadow-2024-dexeedatasheet;shadow-2026-dexeeproductpage;lin-2025-iopreview;deepmind-2024-demostart;deepmind-2024-blog;therobotreport-2025-dexee
notes: >
  Standard DEX-EE configuration is 3 fingers, non-anthropomorphic/symmetric
  layout; a "DEX-EE Chiral" variant repositions the third finger to act as an
  opposable thumb for human-like/teleoperation use, same joint/actuator counts.
  This stub covers the standard (symmetric) configuration. Overactuated
  tendon-remote design: each finger has 4 kinematic joints (1 abduction/adduction
  + 3 flex/extend) driven by 5 motors in an "N+1" antagonistic/redundant
  configuration -> 12 kinematic DoF, 12 independently-commandable joint DoF,
  15 physical motors total across the hand (5/finger x 3 fingers). Tactile
  sensing is genuinely multimodal (vision-based distal + magnetic
  middle/proximal), which the single-value tactile_type schema field cannot
  fully represent -- see field provenance.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Shadow DEX-EE (standard/symmetric 3-finger configuration; "DEX-EE Chiral" variant also exists) | shadow-2024-dexeedatasheet |
| manufacturer | Shadow Robot Company Ltd, developed in collaboration with Google DeepMind | shadow-2024-dexeedatasheet; deepmind-2024-blog |
| year_introduced | 2024 (spec doc: Alpha 24/4/2024, Release 08/05/2024) | shadow-2024-dexeedatasheet |
| hand_class | tendon-driven | shadow-2024-dexeedatasheet |
| n_dof | 12 (3 fingers x 4 joints: 1 base abduction/adduction (J0) + 3 flex/extend (J1-J3)) | shadow-2024-dexeedatasheet; deepmind-2024-demostart |
| n_doa | 12 (independently commandable joint torques via "N+1 calculator"; 15 physical motors implement these 12 DoF in an over-actuated antagonistic scheme) | shadow-2024-dexeedatasheet; deepmind-2024-demostart |
| n_fingers | 3 | shadow-2024-dexeedatasheet |
| actuation | tendon-remote (5 Maxon DC motors per finger, housed in the finger base, driving joints via tendons; 10 kHz local force-control loop per motor) | shadow-2024-dexeedatasheet |
| backdrivable | unclear (datasheet describes "active compliance" achieved via the 10 kHz tendon-force control loop, not passive/mechanical backdrivability) | shadow-2024-dexeedatasheet |
| joint_torque_sensing | yes (tendon force sensor per motor, 5 per finger, 4 mN resolution, 1000 Hz) | shadow-2024-dexeedatasheet |
| fingertip_force_n | 8 ("at least 8N force at the fingertip"); distal tactile sensor separately specified with force dynamic range from 0.01N to 18N (from a downstream press source, not the datasheet) | shadow-2024-dexeedatasheet; therobotreport-2025-dexee |
| payload_kg | unclear | shadow-2024-dexeedatasheet |
| mass_g | 4100 (whole 3-fingered hand); 1200 g per individual finger module | shadow-2024-dexeedatasheet; lin-2025-iopreview |
| repeatability_mm | unclear | shadow-2024-dexeedatasheet |
| control_freq_hz | 1000 (host joint-position PID loop); underlying per-motor tendon-force PID loop runs at 10,000 Hz; DemoStart policy queried at 20 Hz with a separate 1 kHz low-level joint controller | shadow-2024-dexeedatasheet; deepmind-2024-demostart |
| comms | EtherCAT (100 Mbps, hand-to-host) + USB 3.0 (distal tactile video feed) + internal FAN bus (Finger Area Network, 3 Mbps) | shadow-2024-dexeedatasheet |
| tactile_present | yes | shadow-2024-dexeedatasheet |
| tactile_type | vision-based (distal phalange: stereo-camera pair tracking ~500 (max 2180) markers in silicone skin, 1280x480 @ 50 FPS per finger); ALSO magnetic (middle + proximal phalanges: 3-axis Hall-effect taxel cells, 12-bit, 100 Hz) — schema forces a single value; vision-based selected as primary because it is the flagship/highest-resolution sensor and covers the fingertip specifically | shadow-2024-dexeedatasheet |
| tactile_coverage | fingertip+phalanx (distal tip = vision sensor; proximal + middle phalanges = optional modular magnetic taxel arrays) | shadow-2024-dexeedatasheet |
| tactile_taxels | unclear as a single number — reported as: 22 magnetic cells (proximal phalanx) + 14 magnetic cells (middle phalanx) = 36 per finger, PLUS ~500 (max 2180) tracked markers per distal vision sensor; DemoStart's real-world evaluation did not use any tactile channels (proprioception + RGB cameras only) | shadow-2024-dexeedatasheet; deepmind-2024-demostart |
| price_usd | unclear (quote-only — "contact Shadow Robot to discuss pricing") | shadow-2026-dexeeproductpage |
| price_year | unclear | n/a |
| open_cad_bom | no | shadow-2024-dexeedatasheet |
| sim_model_mjcf | TBD-local | n/a |
| sim_model_urdf | TBD-local | n/a |
| menagerie_dir | TBD-local | n/a |
| primary_citation | shadow-2024-dexeedatasheet | — |

## Sources
- `shadow-2024-dexeedatasheet` — Shadow Robot Company, "Shadow DEX-EE Series Specifications v1.0" (Release 08/05/2024). Type: datasheet. URL: https://shadowrobot.com/wp-content/uploads/2026/05/Shadow-DEX-EE-Series-Technical-Specifications.pdf . Verified: yes (fetched and parsed full PDF text).
- `shadow-2026-dexeeproductpage` — Shadow Robot Company, "DEX-EE Series." Type: product-page. URL: https://shadowrobot.com/dex-ee_series/ . Verified: yes.
- `lin-2025-iopreview` — "A comprehensive review of dexterous robotic hands: design, implementation, and evaluation," Bioinspir. Biomim., 2025 (competing survey #2). Type: survey. URL: https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1 . Verified: yes. Independently corroborates n_dof=12, n_doa=12, mass=4100 g total / 1200 g per finger.
- `deepmind-2024-demostart` — Zhu, Frey, et al. (Google DeepMind), "DemoStart: Demonstration-led auto-curriculum applied to sim-to-real with multi-fingered robots," arXiv:2409.06613, 2024. Type: individual-paper. URL: https://arxiv.org/abs/2409.06613 (fetched via https://ar5iv.labs.arxiv.org/html/2409.06613). Verified: yes. This paper is the primary published evidence of DEX-EE being used for a real learning method; confirms hand = "over-actuated tendon-driven robot hand with 3 fingers, each with 4 joints and 5 actuators" = DEX-EE.
- `deepmind-2024-blog` — Google DeepMind, "Our latest advances in robot dexterity" (blog post linking to DemoStart). Type: product-page (company blog, not peer-reviewed). URL: https://deepmind.google/blog/advances-in-robot-dexterity/ . Verified: yes. Reports real-hardware success rates for cube reorientation (97%), lift (97%), plug-socket insertion (64%), and simulation-only rates for bolt tightening (98%) and tool tidying (98%).
- `therobotreport-2025-dexee` — "DEX-EE hand helps Google DeepMind advance robotic manipulation," The Robot Report, Jan 30 2025. Type: product-page (trade press). URL: https://www.therobotreport.com/rbr50-company-2025/dex-ee-hand-helps-google-deepmind-advance-robotic-manipulation/ . Verified: fetch returned HTTP 403 on direct WebFetch; content obtained instead via WebSearch snippet only — treat with lower confidence, flagged.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | DemoStart: demonstration-led auto-curriculum RL trained in MuJoCo simulation with domain randomization, zero-shot transferred to the physical DEX-EE hand; policy operates from RGB images (4 cameras) + proprioception at 20 Hz with a 1 kHz low-level joint controller; no tactile channels used despite the hand's tactile sensors being available | deepmind-2024-demostart | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "cube reorientation" (real-world success 97%, sim >98%) | in-hand-reorientation | deepmind-2024-demostart |
| "lifting" a plug (real-world success 97%) | grasping | deepmind-2024-demostart |
| "plug-socket insertion" (real-world success 64%) | assembly | deepmind-2024-demostart |
| "nut and bolt threading" / bolt tightening (simulation only, 99.8%) | assembly | deepmind-2024-demostart |
| "screwdriver in cup" / tool tidying (simulation only, 98.6%) | tool-use | deepmind-2024-demostart |

## Conflicts noted
- **None found on core kinematics/mass.** n_dof=12, n_doa=12, and mass=4100 g agree across the vendor datasheet (`shadow-2024-dexeedatasheet`), the independent survey (`lin-2025-iopreview`), and the DemoStart paper's own hardware description (`deepmind-2024-demostart`) — an unusually clean three-way agreement for this dataset.
- **Fingertip force figures disagree in framing, not necessarily in fact.** The vendor datasheet states a single minimum figure ("at least 8N force at the fingertip"). A secondary press source (`therobotreport-2025-dexee`, lower-confidence — WebFetch was blocked with HTTP 403 on this one) separately describes the *tactile sensor's* dynamic range as 0.01N-18N. These are plausibly two different quantities (actuator fingertip force vs. tactile sensor dynamic range) rather than a true conflict, but both are recorded since the press source was not independently re-verified.
- **Tactile-sensor taxonomy does not fit the schema's single-value `tactile_type` field.** DEX-EE mixes a vision-based distal sensor with magnetic (Hall-effect) proximal/middle sensors; recorded as vision-based here (primary/flagship sensor) with the magnetic component noted in `notes` and field provenance rather than silently dropped.
