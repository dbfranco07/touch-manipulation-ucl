---
hand_name: Unitree Dex5-1
manufacturer: Unitree Robotics
year_introduced: 2025
hand_class: underactuated
availability: humanoid-integrated
n_dof: 20
n_doa: 16
n_fingers: 5
actuation: unclear
backdrivable: yes
joint_torque_sensing: yes
fingertip_force_n: 10
payload_kg: 4.5
mass_g: 1100
repeatability_mm: 1
control_freq_hz: 1000
comms: USB2.0
tactile_present: optional
tactile_type: unclear
tactile_coverage: full-hand
tactile_taxels: 94
price_usd: unclear
price_year: unclear
open_cad_bom: partial
sim_model_mjcf: no
sim_model_urdf: yes
menagerie_dir: none
primary_citation: unitree-2025-dex5-1-product-page
spec_source_keys: unitree-2025-dex5-1-product-page;openelab-2025-dex5-1-review;robostore-2025-dex5-1-product-page;humanoidguide-2025-dex5-1-product-page;unitreerobotics-github-2025-dex5-1-urdf;unitree-x-2025-dex5-announcement
notes: "Unitree used three closely related names across its own materials: 'Dex5' was the name used at the April 2025 teaser/demo (Weibo/X video, 20 DoF 16 active + 4 passive, '94 touch points (optional)'); 'Dex5-1' is the shipping product SKU on unitree.com and at resellers (same 20/16/4 DoF spec, tactile sensing framed as an add-on) — this is the SKU chosen for hand_name. 'Dex5-1P' is the tactile variant name used by some resellers/reviewers (OpenELAB, RobotShop) for the same hand with the 94-sensor tactile package populated as standard; on unitree.com's own Dex5-1 page tactile sensing is described as an optional feature rather than a separate model number. Treated tactile_present as 'optional' rather than assuming Dex5-1P is a hard separate SKU, since the primary vendor page does not draw that line explicitly. Actuation: sources describe 'hollow-cup motors' plus 'proprietary micro force-controlled composite transmission joints' (12 of these) and 4 gear-driven joints, but no source maps this explicitly onto the servo/BLDC-direct/tendon-remote/pneumatic/SEA vocabulary, so left unclear rather than inferred from 'hollow-cup motor' or 'anthropomorphic' language. tactile_type similarly left unclear: sources call the 94 sensing points 'pressure sensors' / 'tactile sensors' with a stated force range (10 g - 2500 g per one source) but never state the transduction technology (resistive/capacitive/barometric/etc). Price is unresolved: two reseller listings disagree by roughly 4x (see Conflicts) and no vendor list price was found, so both price_usd and price_year are marked unclear rather than picking one. Mass and payload also conflict across sources (see Conflicts). No public MJCF was found for this hand (unitree_mujoco covers only Go2/B2/H1-class locomotion bodies); URDF for both left and right Dex5-1 hands is public in unitreerobotics/unitree_ros under robots/dexterous_hand_description/dex5_1/ (Dex5-URDF-L, Dex5-URDF-R), which is why open_cad_bom is 'partial' (mesh+URDF public, no BOM/manufacturing drawings found) rather than 'yes'. Availability marked 'humanoid-integrated' since Dex5-1 is marketed and sold specifically as the hand end-effector for Unitree's G1/H1/H1-2/H2 humanoids (per-side variants for each robot are the actual reseller SKUs), even though it can also be purchased as a standalone unit."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Unitree Dex5-1 | unitree-2025-dex5-1-product-page |
| manufacturer | Unitree Robotics | unitree-2025-dex5-1-product-page |
| year_introduced | 2025 (teased as "Dex5" April 2025 via Weibo/X; productized as Dex5-1 on unitree.com and at resellers same year) | unitree-x-2025-dex5-announcement; unitree-2025-dex5-1-product-page |
| hand_class | underactuated (20 DoF vs 16 active DoA — 4 explicitly passive joints) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review |
| availability | humanoid-integrated (sold as per-side hand attachments for Unitree G1/H1/H1-2/H2) | robostore-2025-dex5-1-product-page; humanoidguide-2025-dex5-1-product-page |
| n_dof | 20 (16 active + 4 passive) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; robostore-2025-dex5-1-product-page; unitree-x-2025-dex5-announcement |
| n_doa | 16 (thumb 4, other four fingers 3 each) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review |
| n_fingers | 5 | unitree-2025-dex5-1-product-page |
| actuation | unclear ("hollow-cup motors" + "12 micro force-controlled composite transmission joints" + 4 gear-driven joints stated, but no source maps this onto the servo/BLDC-direct/tendon-remote/pneumatic/SEA vocabulary) | openelab-2025-dex5-1-review; humanoidguide-2025-dex5-1-product-page |
| backdrivable | yes ("smooth backdrivability... eliminating the stiff, mechanical feel", stated on both the vendor page and independent review) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review |
| joint_torque_sensing | yes ("real-time feedback for joint position, velocity, torque, temperature") | openelab-2025-dex5-1-review |
| fingertip_force_n | 10 | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; robostore-2025-dex5-1-product-page |
| payload_kg | 4.5 (max, palm-side orientation; 3.5 kg palm-down — see Conflicts for humanoid.guide's 5 kg figure) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; robostore-2025-dex5-1-product-page |
| mass_g | 1100 (unitree.com's own figure; see Conflicts — three secondary/reseller sources all say 1000 g) | unitree-2025-dex5-1-product-page |
| repeatability_mm | 1 (±1 mm fingertip positioning) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; robostore-2025-dex5-1-product-page |
| control_freq_hz | 1000 (stated as "communication rate 1000Hz" over USB2.0) | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review |
| comms | USB2.0 | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; robostore-2025-dex5-1-product-page |
| tactile_present | optional (94-sensor package described as an add-on/optional feature on the vendor page; some resellers market it under a distinct "Dex5-1P" name) | unitree-2025-dex5-1-product-page; humanoidguide-2025-dex5-1-product-page |
| tactile_type | unclear (called "pressure sensors"/"tactile sensors" with a stated 10 g-2500 g perception range, but transduction technology — resistive/capacitive/barometric/etc — is never stated) | openelab-2025-dex5-1-review |
| tactile_coverage | full-hand (10 in palm, 6 per fingertip, 6 along each finger/phalanx, 6 at the root of the four non-thumb fingers) | openelab-2025-dex5-1-review |
| tactile_taxels | 94 | unitree-2025-dex5-1-product-page; openelab-2025-dex5-1-review; unitree-x-2025-dex5-announcement |
| price_usd | unclear (two reseller quotes conflict ~4x — see Conflicts; no vendor list price found) | robostore-2025-dex5-1-product-page; humanoidguide-2025-dex5-1-product-page |
| price_year | unclear (no reliable single price to attach a year to) | — |
| open_cad_bom | partial (URDF + meshes public on GitHub; no BOM or manufacturing drawings found) | unitreerobotics-github-2025-dex5-1-urdf |
| sim_model_mjcf | no (not found in unitree_mujoco or elsewhere; that repo covers only Go2/B2/H1-class locomotion bodies) | — |
| sim_model_urdf | yes (Dex5-URDF-L and Dex5-URDF-R present) | unitreerobotics-github-2025-dex5-1-urdf |
| menagerie_dir | none (checked local mujoco_menagerie/; only unitree_a1, unitree_g1, unitree_go1, unitree_go2, unitree_h1, unitree_z1 exist, none of which are Dex5-1) | — |

## Sources
- `unitree-2025-dex5-1-product-page` — Unitree Robotics, "Dex5-1 — Smart Adaptability, Instant Responsiveness" product page. Type: product-page. URL: https://www.unitree.com/Dex5-1/. Verified: yes (fetched successfully, twice, consistent content).
- `openelab-2025-dex5-1-review` — OpenELAB Technology Ltd., "Unitree Dex5-1 Tactile Hand Review & Specs: 20-DOF Robotic Manipulation." Type: product-page (third-party technical review/write-up). URL: https://openelab.io/blogs/learn/unitree-dex5-1-tactile-hand-review-20-dof-robotic-manipulation. Verified: yes (fetched successfully).
- `robostore-2025-dex5-1-product-page` — RoboStore, "Unitree Dex5-1 Robotic Hand (Individual)." Type: product-page (reseller). URL: https://robostore.com/products/unitree-dex5-1. Verified: yes (fetched successfully). Price figure is a reseller quote, not a Unitree list price.
- `humanoidguide-2025-dex5-1-product-page` — Humanoid.guide, "Unitree Dex5-1 Robotic Dexterous Hand with Tactile Sensing." Type: product-page (reseller/aggregator). URL: https://humanoid.guide/product/dex5-1/. Verified: yes (fetched successfully). Price figure is a reseller quote, not a Unitree list price.
- `unitreerobotics-github-2025-dex5-1-urdf` — Unitree Robotics, `unitree_ros` GitHub repository, `robots/dexterous_hand_description/dex5_1/` (contains `Dex5-URDF-L`, `Dex5-URDF-R`). Type: datasheet (source assets). URL: https://github.com/unitreerobotics/unitree_ros/tree/master/robots/dexterous_hand_description/dex5_1. Verified: yes (fetched, folder listing confirmed; individual URDF file contents not opened).
- `unitree-x-2025-dex5-announcement` — Unitree Robotics (@UnitreeRobotics), X/Twitter post announcing "Dex5 Dexterous Hand," April 2, 2025. Type: product-page (vendor social-media announcement). URL: https://x.com/UnitreeRobotics/status/1906973346266534224. Verified: no (only seen via WebSearch snippet, not directly fetched). Not used as sole support for any numeric cell — all figures it repeats (20 DoF, 16 active + 4 passive, 94 sensors) are corroborated by `unitree-2025-dex5-1-product-page` and `openelab-2025-dex5-1-review`.
- `robotics247-2025-dex5-1-release` — Robotics 24/7, "Unitree releases new Dex5-1 humanoid robot hand." Type: product-page (trade press). URL: https://www.robotics247.com/article/unitree-releases-new-dex5-1-humanoid-robot-hand. Verified: no (WebFetch returned HTTP 403). Not used for any field value.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual paper or survey was found in this pass that confirms running a trained policy specifically on the Unitree Dex5-1/Dex5-1P hardware. Two arXiv papers surfaced by a search combining "Unitree Dex5" with policy-learning terms — "Learning to Grasp Anything by Playing with Random Toys" (arXiv 2510.12866) and the "GR-Dexter Technical Report" (arXiv 2512.24210) — were checked directly: the toy-grasping paper's abstract does not name a Dex5/Dex5-1 hand at all (hardware described only as "simulation and physical robots"), and GR-Dexter describes "a compact 21-DoF robotic hand" of unstated manufacturer, which does not match Dex5-1's 20 DoF (16+4) figure. Neither is cited here as Dex5-1 evidence. | — | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| unclear — no task-level research evaluation (as opposed to vendor demo footage of card-playing/orange-picking-style marketing clips) was found tying a specific reported task/trial to the Dex5-1 hand in this pass | — | — |

## Conflicts noted
- **Mass**: 1100 g (`unitree-2025-dex5-1-product-page`, fetched twice with consistent result) vs 1000 g (`openelab-2025-dex5-1-review`, `robostore-2025-dex5-1-product-page`, `humanoidguide-2025-dex5-1-product-page`). Recorded 1100 g as the vendor-page figure but three independent secondary/reseller sources agree on 1000 g instead — not resolved.
- **Payload**: 3.5 kg (palm-down) / 4.5 kg (palm-side) consistently across `unitree-2025-dex5-1-product-page`, `openelab-2025-dex5-1-review`, and `robostore-2025-dex5-1-product-page`, vs a flat 5 kg figure from `humanoidguide-2025-dex5-1-product-page`. Recorded 4.5 kg (the max of the majority figure) in the frontmatter; the 5 kg figure is not corroborated elsewhere.
- **Price**: $25,000 USD (`robostore-2025-dex5-1-product-page`, individual-hand reseller listing) vs $6,000 USD (`humanoidguide-2025-dex5-1-product-page`, reseller listing) — roughly a 4x discrepancy with no stated bundle/pair vs. single-unit distinction found to explain it, and no Unitree vendor list price located. Left `price_usd`/`price_year` as `unclear` in the frontmatter rather than choosing one.
- **DoF-vs-DoA convention / naming**: "Dex5" (April 2025 teaser name) and "Dex5-1" (shipping product name) report identical 20/16/4 DoF figures across all sources checked — treated as the same underlying design under different marketing names rather than a genuine spec conflict, but flagged since the two names are sometimes used interchangeably in press coverage.
- **Availability status**: `robostore-2025-dex5-1-product-page` states "not yet available for purchase and do not have a confirmed release date" while RobotShop-style reseller listings (seen only in search snippets, not fetched/verified) list per-robot Dex5-1/Dex5-1P variants (H1, H1-2, H2, left/right, pair) as orderable line items. Not resolved — may reflect the pages being indexed at different points in the product's rollout.
- **EtherCAT tag**: one WebSearch result surfaced an "EtherCAT" product tag associated with Dex5-1 pages, but a direct re-fetch of `unitree-2025-dex5-1-product-page` found only "USB2.0" mentioned in the body text, with no EtherCAT or CAN reference. Recorded comms as USB2.0 only; the EtherCAT tag is unexplained and not used.
