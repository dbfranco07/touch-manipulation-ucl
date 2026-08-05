---
hand_name: Robot Era XHand1
manufacturer: Robot Era (星动纪元 / Xingdong Era), Beijing
year_introduced: 2024
hand_class: fully-actuated-rigid
availability: research-product
n_dof: 12
n_doa: 12
n_fingers: 5
actuation: BLDC-direct
backdrivable: yes
joint_torque_sensing: yes
fingertip_force_n: 15
payload_kg: 25
mass_g: 1100
repeatability_mm: unclear
control_freq_hz: 83
comms: EtherCAT; RS-485
tactile_present: yes
tactile_type: unclear
tactile_coverage: fingertip
tactile_taxels: 600
price_usd: 16800
price_year: 2026
open_cad_bom: unclear
sim_model_mjcf: no
sim_model_urdf: no
menagerie_dir: none
primary_citation: aifitlab-2026-xhand1-product-page
spec_source_keys: aifitlab-2026-xhand1-product-page;humanoidguide-2026-xhand1-product-page;roboticstomorrow-2024-xhand-debut;manufacturingtomorrow-2024-xhand-debut;dexmachina-2025-arxiv;robotology-yarp-xhand-github;robotera-2026-official-site-attempt
notes: >
  n_dof/n_doa recorded equal (12) because every source describes XHand1 as "12
  fully/active degrees of freedom" driven by individually gear-driven,
  force-controlled joint modules (quasi-direct-drive) — no source states a
  joint-count-vs-motor-count mismatch, so underactuation is not asserted.
  actuation coded as BLDC-direct from the explicit "full-gear Quasi-Direct
  Drive transmission with decoupled, locally positioned active joints"
  description (aifitlab); no source names the motor type more specifically
  (e.g., no confirmation of BLDC vs. another motor family beyond "QDD"), so
  treat with residual caution. tactile_type left unclear: every source
  describes function ("3D force + temperature array sensing", "highly
  sensitive array sensors") but none names the transduction technology
  (resistive/capacitive/piezoresistive/etc.), and none describes a camera, so
  vision-based was not assumed either. tactile_taxels = 600 is a derived
  figure: aifitlab states a 12x10 grid (120 taxels) per fingertip x 5
  fingertips; an earlier WebSearch synthesis phrased the same fact as
  "270-degree (10x12x5)" resolution, consistent with 120/finger. joint_torque_sensing
  = yes is based on per-joint current-loop force control plus current
  monitoring (aifitlab: "position, velocity, temperature, and current (torque)
  monitored at each joint") — this is current-based torque *estimation*, not
  confirmed to be a dedicated strain-gauge torque sensor; flagged rather than
  silently treated as equivalent to a direct torque sensor. price_usd/price_year:
  neither figure traces to a RobotEra-operated page (robotera.com's own product
  page returned only a page header on WebFetch, no usable specs) — both
  $16,800 (aifitlab, "with tactile sensor" configuration) and $14,000
  (humanoid.guide, undifferentiated) are reseller-listed prices with no stated
  quote date, so price_year is set to 2026 as the observed-listing year, not a
  vendor-stated year; treat both prices as soft. open_cad_bom left unclear: no
  source affirms or denies public CAD/BOM availability. No public MJCF/URDF
  repository was found; the only GitHub hit (robotology/yarp-device-xhand) is
  a YARP communication driver over EtherCAT, confirmed to contain no model
  files. A separate WebSearch snippet referenced "the URDF file of the XHand"
  being used by an unspecified paper to reverse-engineer geometry from STL
  meshes, implying RobotEra ships a URDF with hardware/SDK purchase, but no
  public/linkable copy was located, so sim_model_urdf stays "no" per the
  publicly-linkable rule.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Robot Era XHand1 (also written XHAND1) | aifitlab-2026-xhand1-product-page; humanoidguide-2026-xhand1-product-page |
| manufacturer | Robot Era (Beijing, China) | roboticstomorrow-2024-xhand-debut; manufacturingtomorrow-2024-xhand-debut |
| year_introduced | 2024 (debuted May 20, 2024, alongside XBot-L humanoid) | roboticstomorrow-2024-xhand-debut; manufacturingtomorrow-2024-xhand-debut |
| hand_class | fully-actuated-rigid (12 DoF, gear-driven force-controlled joint modules, no underactuation stated) | aifitlab-2026-xhand1-product-page |
| availability | research-product (sold standalone via resellers/RobotShop to research labs; also integrated on RobotEra's own humanoid) | aifitlab-2026-xhand1-product-page; humanoidguide-2026-xhand1-product-page |
| n_dof | 12 (thumb 3, index 3, middle/ring/little 2 each) | aifitlab-2026-xhand1-product-page; roboticstomorrow-2024-xhand-debut |
| n_doa | 12 ("fully/active" DoF language, no stated motor-count mismatch) | aifitlab-2026-xhand1-product-page |
| n_fingers | 5 | aifitlab-2026-xhand1-product-page; roboticstomorrow-2024-xhand-debut |
| actuation | BLDC-direct (from "full-gear Quasi-Direct Drive transmission with decoupled, locally positioned active joints") | aifitlab-2026-xhand1-product-page |
| backdrivable | yes ("back-drive damping coefficient ≤0.1 Nm"; also "ensures back-drivability for enhanced impact resistance") | aifitlab-2026-xhand1-product-page; humanoidguide-2026-xhand1-product-page |
| joint_torque_sensing | yes (current-loop based; "current (torque) monitored at each joint") — see notes | aifitlab-2026-xhand1-product-page |
| fingertip_force_n | 15 (max per fingertip); distinct from 80N whole-hand grip figure | aifitlab-2026-xhand1-product-page |
| payload_kg | 25 (palm-up max grasp); 16 (palm-left) also stated — see Conflicts | aifitlab-2026-xhand1-product-page; humanoidguide-2026-xhand1-product-page |
| mass_g | 1100 | aifitlab-2026-xhand1-product-page; humanoidguide-2026-xhand1-product-page |
| repeatability_mm | unclear — not published in any source found | — |
| control_freq_hz | 83 (stated "whole-hand control rate") | aifitlab-2026-xhand1-product-page |
| comms | EtherCAT (primary); RS-485 also listed | aifitlab-2026-xhand1-product-page; robotology-yarp-xhand-github |
| tactile_present | yes | aifitlab-2026-xhand1-product-page; roboticstomorrow-2024-xhand-debut |
| tactile_type | unclear (function described — 3D force + temperature array — but no source names resistive/capacitive/piezoresistive/vision-based transduction) | — |
| tactile_coverage | fingertip (five fingertip array sensors, "270° encircling") | aifitlab-2026-xhand1-product-page |
| tactile_taxels | 600 (120-taxel 12x10 grid per fingertip x 5 fingertips) | aifitlab-2026-xhand1-product-page |
| price_usd | 16800 (aifitlab, "with tactile sensor" config); conflicts with humanoid.guide's flat $14,000 — see Conflicts | aifitlab-2026-xhand1-product-page |
| price_year | 2026 (observed listing year, not a stated vendor quote date) | aifitlab-2026-xhand1-product-page |
| open_cad_bom | unclear — no source addresses public CAD/BOM availability | — |
| sim_model_mjcf | no — no public repository found | — |
| sim_model_urdf | no — only a YARP driver repo found (no model files); a possibly-existing SDK-bundled URDF referenced obliquely in one search snippet is not publicly linkable | robotology-yarp-xhand-github |
| menagerie_dir | none (confirmed absent from local `mujoco_menagerie/` checkout) | — |
| primary_citation | aifitlab-2026-xhand1-product-page | — |
| notes | see frontmatter | — |

## Sources
- `aifitlab-2026-xhand1-product-page` — AIFITLAB, "ROBOTERA XHAND 1" product page. Type: product-page (reseller). URL: https://aifitlab.com/products/robotera-xhand-1. Verified: yes (fetched successfully; most detailed technical breakdown found of any source, including control frequency, comms, backdrive damping, and price tiers).
- `humanoidguide-2026-xhand1-product-page` — Humanoid.guide, "Robotera XHAND1 – 12-DoF Dexterous Robotic Hand." Type: product-page (reseller/directory). URL: https://humanoid.guide/product/xhand1/. Verified: yes (fetched successfully).
- `roboticstomorrow-2024-xhand-debut` — RoboticsTomorrow, "Humanoid Robot Developer Robot Era Debuts Dexterous, Versatile XHand for Object Manipulation" (2024-05-20). Type: product-page (press/trade coverage). URL: https://www.roboticstomorrow.com/news/2024/05/20/humanoid-robot-developer-robot-era-debuts-dexterous-versatile-xhand-for-object-manipulation/22602/. Verified: yes.
- `manufacturingtomorrow-2024-xhand-debut` — ManufacturingTomorrow, same press release text as above (2024-05-20). Type: product-page (press/trade coverage). URL: https://www.manufacturingtomorrow.com/news/2024/05/20/humanoid-robot-developer-robot-era-debuts-dexterous-versatile-xhand-for-object-manipulation/22783/. Verified: yes.
- `dexmachina-2025-arxiv` — Wang et al., "DexMachina: Functional Retargeting for Bimanual Dexterous Manipulation," arXiv:2505.24853 (2025). Type: individual-paper. URL: https://arxiv.org/abs/2505.24853 (HTML fetched at https://arxiv.org/html/2505.24853). Verified: yes (HTML version fetched successfully; PDF version exceeded fetch size limit).
- `robotology-yarp-xhand-github` — robotology, `yarp-device-xhand` GitHub repository ("Device to use the Robotera XHand1 with yarp"). Type: datasheet (source code/driver, used only to confirm EtherCAT interface and absence of model files). URL: https://github.com/robotology/yarp-device-xhand. Verified: yes (fetched successfully).
- `robotera-2026-official-site-attempt` — Robot Era, official site, attempted URLs https://www.robotera.com/en/product/xhand1 and https://www.robotera.com/en/product/xhand.html. Type: product-page (manufacturer). Verified: no — both fetches returned only a page header/banner ("Beijing Xingdong Era | Industry's Only Embodied AI with Full-Stack Self-Developed Hardware and Software"), no usable specification content (likely JS-rendered SPA not captured by static fetch). Not used to support any field value.
- `robotshop-2024-xhand1-manual-pdf` — RobotShop-hosted, "X-Hand 1 Product Manual V1.0" (dated 2024-10-15), the manufacturer's own PDF manual distributed via a reseller CDN. Type: datasheet. URL: https://cdn.robotshop.com/media/E/ERA/RB-Era-01/pdf/x-hand-product-manual-1-0.pdf. Verified: no — PDF fetched (200 OK) but content is image/scan-based; no machine-readable text could be extracted, so no field value in this stub is supported by it. Listed for the audit trail only.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| hybrid (RL-sim2race + imitation-human-video) | DexMachina trains a "curriculum-based RL algorithm" using a "virtual object controller" whose influence decays over training, guided by both task reward and motion-imitation auxiliary rewards derived from kinematic retargeting of human hand-object demonstrations (ARCTIC dataset clips). XHand is one of six embodiments benchmarked (alongside Allegro, Inspire, Schunk, Ability, and a sixth hand); example task: "XHand policy follows the human demonstrator to use the left hand to hold up the object and the right hand to close the cover" (Notebook task). | dexmachina-2025-arxiv | Robot Era's own XHand is used as one of several third-party evaluation embodiments in this academic paper — this is external research using the hand, not RobotEra's own published training method. |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "use the left hand to hold up the object and the right hand to close the cover" (Notebook task, bimanual, articulated object) | bimanual | dexmachina-2025-arxiv |
| Mixer task (lid-closing on an articulated container, evaluated across all benchmarked hands including XHand) | assembly | dexmachina-2025-arxiv |
| Vendor-demo tasks on XBot-L: "chucking plush toys into a box, cutting a withered leaf from a plant stem, handling robotic gears, pumping a balloon, and shooting plastic marbles" (marketing demonstration, not a reported quantitative trial) | other | roboticstomorrow-2024-xhand-debut; manufacturingtomorrow-2024-xhand-debut |

## Conflicts noted
- **Payload/grasp capacity**: `aifitlab-2026-xhand1-product-page` and `humanoidguide-2026-xhand1-product-page` both state 16 kg (palm-left) / 25 kg (palm-up) maximum grasp. A separate, more widely circulated marketing phrase — "lifts over 5kg with a single finger, more than 20kg with four fingers, over 24kg with the entire hand" — appears repeated verbatim across several reseller/press pages (RobotShop, Ghostysky, ManufacturingTomorrow-style copy) but was only ever obtained through WebSearch's synthesized summaries, never through a successful direct WebFetch of a specific page stating it; it is not backed by any `Verified: yes` source in this stub and is therefore not used for `payload_kg`, only flagged here.
- **Price**: `aifitlab-2026-xhand1-product-page` gives a tiered price of $6,000 (without tactile sensor) to $16,800 (with tactile sensor); `humanoidguide-2026-xhand1-product-page` gives a single flat figure of $14,000 with no configuration noted. Neither is a RobotEra-operated page (the official robotera.com pages returned no usable content on fetch), and neither states an explicit quote date — both are reseller list prices as observed in 2026.
- **Fingertip force vs. whole-hand grip force**: 15 N maximum per-fingertip force (`aifitlab-2026-xhand1-product-page`) and 80 N maximum whole-hand grip force (`roboticstomorrow-2024-xhand-debut`, `manufacturingtomorrow-2024-xhand-debut`) are not necessarily contradictory (different measurement basis) but are easy to conflate; recorded separately and flagged for that reason.
- **Torque sensing convention**: `joint_torque_sensing: yes` in this stub reflects current-based torque estimation via current-loop force control ("current (torque) monitored at each joint," `aifitlab-2026-xhand1-product-page`), not a confirmed dedicated strain-gauge/torque-sensor readout. No source distinguishes these explicitly, so the distinction is noted rather than resolved.
- **DoF/DoA convention**: all sources describe XHand1 uniformly as "12 active/fully active degrees of freedom" without ever separating a joints-before-coupling count from an independent-actuator count, unlike hands (e.g., underactuated designs) where the two diverge. Recorded n_dof = n_doa = 12 on that basis; flagged because no source explicitly confirms this equality rather than simply not mentioning underactuation.
