---
hand_name: SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH)
manufacturer: SCHUNK GmbH & Co. KG
year_introduced: unclear
hand_class: underactuated
n_dof: 20
n_doa: 9
n_fingers: 5
actuation: servo
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: 0.85
mass_g: 1300
repeatability_mm: unclear
control_freq_hz: unclear
comms: RS-485
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: 0
price_usd: unclear
price_year: unclear
open_cad_bom: unclear
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: ruehl-2014-svh
spec_source_keys: [schunk-2026-svh-product, schunk-2026-svh-manual, roscomponents-2026-svh-specs, imitation-survey-2025-svh, xu-2025-svh, ruehl-2014-svh, standardbots-2026-svh-blog]
notes: "Underactuated anthropomorphic hand; 20 joints driven by 9 motors via mechanical coupling (cf. researchgate title 'Teleoperation of the SCHUNK S5FH under-actuated anthropomorphic hand'). No factory-standard tactile sensing per two independent sources. price_usd left unclear in frontmatter because the only number found (~$30,000, standardbots-2026-svh-blog) is explicitly labeled an estimate by a third-party blog, not a manufacturer quote or a figure seen in a paper -- see Conflicts."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | SVH 5-Finger Servo-Electric Gripping Hand | schunk-2026-svh-product |
| manufacturer | SCHUNK GmbH & Co. KG | schunk-2026-svh-product |
| hand_class | underactuated | ruehl-2014-svh (title reference to "under-actuated anthropomorphic hand" for the same SVH/S5FH platform) |
| n_dof | 20 (joints) | roscomponents-2026-svh-specs; xu-2025-svh ("20 joints and nine active degrees of freedom"); imitation-survey-2025-svh (table: DoF=20) |
| n_doa | 9 (active drives) | schunk-2026-svh-product ("nine drives"); roscomponents-2026-svh-specs; xu-2025-svh; imitation-survey-2025-svh (table: DoA=9) |
| n_fingers | 5 | schunk-2026-svh-product; roscomponents-2026-svh-specs |
| actuation | servo (servo-electric, 24 V DC) | schunk-2026-svh-product; roscomponents-2026-svh-specs |
| mass_g | 1300 g (1.3 kg) | roscomponents-2026-svh-specs; imitation-survey-2025-svh (table: weight 1.3 kg) |
| payload_kg | 0.85 kg | imitation-survey-2025-svh (table row) |
| comms | RS-485 | schunk-2026-svh-manual (ManualsLib excerpt: "RS 485" and USB) |
| tactile_present | no | imitation-survey-2025-svh (table: tactile sensors = "no"); xu-2025-svh ("absence of fingertip tactile sensors in our robotic system") |
| tactile_type | none | imitation-survey-2025-svh; xu-2025-svh |
| tactile_coverage | none | imitation-survey-2025-svh; xu-2025-svh |
| primary_citation | ruehl-2014-svh | dblp.org record (confirmed authors/venue/year), IEEE Xplore DOI 10.1109/ROBIO.2014.7090710 |

All other frontmatter fields (year_introduced, backdrivable, joint_torque_sensing, fingertip_force_n, repeatability_mm, control_freq_hz, price_usd, price_year, open_cad_bom) were searched for and NOT found in any fetched source; left as `unclear`.

## Sources
- `schunk-2026-svh-product` — SCHUNK, "SVH 5-finger servo-electric gripping hand" product page. Type: product-page. URL: https://schunk.com/us/en/gripping-systems/special-gripper/svh/c/PGR_3161. Verified: yes.
- `schunk-2026-svh-manual` — SCHUNK, "SVH Assembly and Operating Manual" (mirrored/indexed by ManualsLib). Type: datasheet. URL: https://www.manualslib.com/manual/2058131/Schunk-Svh.html. Verified: yes.
- `roscomponents-2026-svh-specs` — ROS Components (authorized SCHUNK reseller), "SVH" product/specs page. Type: product-page. URL: https://www.roscomponents.com/product/svh-hand/. Verified: yes.
- `imitation-survey-2025-svh` — "Interactive Imitation Learning for Dexterous Robotic Manipulation: Challenges and Perspectives — A Survey" (2025), comparative hardware Table 1, row "Schunk SVH". Type: survey. URL: https://arxiv.org/html/2506.00098v2. Verified: yes. (Not one of the 7 listed survey candidates, but independently found and confirmed to contain an SVH-specific comparison row; used as the required independent cross-check source.)
- `xu-2025-svh` — Xu, W., Zhao, Y., Guo, W., Sheng, X., "Hierarchical Reinforcement Learning for Articulated Tool Manipulation with Multifingered Hand", accepted IROS 2025. Type: individual-paper. URL: https://arxiv.org/html/2507.06822v1. Verified: yes. Uses a physical Schunk SVH hand for real-robot tool-manipulation experiments.
- `ruehl-2014-svh` — Ruehl, S.W., Parlitz, C., Heppner, G., Hermann, A., Roennau, A., Dillmann, R., "Experimental evaluation of the Schunk 5-Finger gripping hand for grasping tasks", IEEE ROBIO 2014, pp. 2465-2470, DOI 10.1109/ROBIO.2014.7090710. Type: individual-paper. URL: https://dblp.org/rec/conf/robio/RuehlPHHRD14.html (citation verified via dblp; IEEE Xplore abstract page at https://ieeexplore.ieee.org/document/7090710/ resolves but content did not render through fetch). Verified: yes (citation metadata), abstract content not independently confirmed.
- `standardbots-2026-svh-blog` — Standard Bots, "The best 5-finger gripper for your robot" (blog post). Type: product-page (third-party blog, not manufacturer). URL: https://standardbots.com/blog/the-best-5-finger-gripper-for-your-robot. Verified: yes. Contains a self-labeled "estimated price" (~$30,000+), payload 4 kg, weight 1.4 kg, gripping force 20-140 N (with an internally inconsistent mention of "1200 N" elsewhere on the same page) and comms "CANopen, EtherCAT" — several of these conflict with more authoritative sources; used only in Conflicts section, not written into frontmatter.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | Encoder trained on synthetic pointclouds to estimate tool-affordance states, policy trained then validated on a real Schunk SVH manipulating a tweezer-like tool (70.8% success rate) | xu-2025-svh | individual-paper |
| analytic/model-based | Systematic experimental evaluation of the (pre-learning) SVH hand executing 14 of 16 Cutkosky taxonomy grasp types and grasping 20 household objects | ruehl-2014-svh | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "manipulate a tweezer-like tool to grasp objects" (spheres, cubes, cylinders, tetrahedra, and daily objects such as vitamin bottles, tape, binder clips) | tool-use | xu-2025-svh |
| executes 14 of 16 Cutkosky grasps; reliably grasps 20 different household objects | grasping | ruehl-2014-svh |

## Conflicts noted
- **Payload**: 0.85 kg (`imitation-survey-2025-svh`, comparative table) vs. ~4 kg (`standardbots-2026-svh-blog`, third-party blog). Frontmatter uses the survey value as the more authoritative/verifiable of the two.
- **Mass**: 1.3 kg (`roscomponents-2026-svh-specs`, `imitation-survey-2025-svh`) vs. 1.4 kg (`standardbots-2026-svh-blog`). Frontmatter uses 1.3 kg (two independent agreeing sources vs. one blog).
- **Communications interface**: RS-485 (`schunk-2026-svh-manual`, official operating manual) vs. "CANopen, EtherCAT" (`standardbots-2026-svh-blog`). Frontmatter uses RS-485 (primary manufacturer documentation).
- **Gripping/fingertip force**: `standardbots-2026-svh-blog` itself is internally inconsistent — prose states "gripping forces up to 1200 N" while its own specs table states "20 N - 140 N" for the same hand. Neither number was corroborated by any other source, so `fingertip_force_n` is left `unclear` in frontmatter rather than picking either blog figure.
- **Price**: only figure found anywhere is `standardbots-2026-svh-blog`'s self-labeled "estimated price ~$30,000+", with no price_year given and no corroboration from `schunk.com` or any paper. Not entered into frontmatter `price_usd` per the rule against recording estimates; recorded here only.
