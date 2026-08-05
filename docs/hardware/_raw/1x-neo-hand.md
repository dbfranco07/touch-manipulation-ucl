---
hand_name: 1X NEO hand
manufacturer: 1X Technologies
year_introduced: 2025
hand_class: tendon-driven
availability: humanoid-integrated
n_dof: unclear
n_doa: unclear
n_fingers: 5
actuation: tendon-remote
backdrivable: yes
joint_torque_sensing: unclear
fingertip_force_n: 45
payload_kg: unclear
mass_g: unclear
repeatability_mm: 0.2
control_freq_hz: unclear
comms: unclear
tactile_present: yes
tactile_type: unclear
tactile_coverage: fingertip+phalanx
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: no
sim_model_urdf: no
menagerie_dir: none
primary_citation: 1x-2026-neos-hands
spec_source_keys: 1x-2026-neos-hands;1x-2025-neo-home-robot;1x-2026-redwood-ai;dronexl-2025-neo-price;forbes-2026-neo-hands;therobotreport-2026-redwood
notes: This hand is the manipulator on 1X Technologies' NEO home humanoid. Two hardware generations of the hand are described across sources and are NOT resolved into one number — see Conflicts. NEO's whole-robot price ($20,000 outright, or $499/month subscription, both plus a $200 refundable deposit) is a ROBOT price covering the full humanoid (chassis, arms, compute, mobility), not the hand; per task instructions this is deliberately NOT placed in price_usd, which is marked unclear. No hand-only price was found from any vendor or press source. No public CAD, BOM, URDF, or MJCF file was found for this hand in any GitHub search or on 1x.tech; the hand is described as "built end-to-end in-house" with no open engineering artifacts. Joint torque sensing is described only indirectly, via "force transparency" arising from the low-gear-ratio backdrivable tendon transmission (motor/tendon tension inferred, not a stated dedicated torque sensor at each joint) — marked unclear rather than inferred as yes. Tactile sensing technology (vision-based/resistive/capacitive/barometric/magnetic) is never named in any source found — only the measurands (normal force, contact location, shear) are given — so tactile_type is marked unclear rather than guessed. The oft-repeated "5 Hz" figure belongs to the Redwood AI policy's inference/control-loop rate, not to the hand's own joint servo control frequency, and was deliberately NOT used for control_freq_hz.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | 1X NEO hand | 1x-2026-neos-hands |
| manufacturer | 1X Technologies | 1x-2026-neos-hands; 1x-2025-neo-home-robot |
| year_introduced | 2025 (NEO consumer robot pre-orders opened Oct 2025, with hands described as "22-degree of freedom five-finger hands"); a substantially redesigned "25 Degree of Freedom (DOF), tendon-driven" hand was announced Jul 9 2026 — see Conflicts | dronexl-2025-neo-price; 1x-2026-neos-hands |
| hand_class | tendon-driven ("1X Tendon Drive", motors in forearm pulling tendons through the wrist) | 1x-2026-neos-hands |
| availability | humanoid-integrated (sold only as part of the NEO humanoid, not as a standalone hand product) | 1x-2025-neo-home-robot |
| n_dof | unclear — see Conflicts (22 vs 25, and ambiguity over whether the 3 wrist DoF belong to "hand" or "arm") | 1x-2026-neos-hands; dronexl-2025-neo-price |
| n_doa | unclear — sources describe the hand as "all of them actuated" but never give a separate motor/actuator count distinct from the DoF count, so joint-count-vs-motor-count cannot be confirmed per the required convention | 1x-2026-neos-hands; forbes-2026-neo-hands |
| n_fingers | 5 ("five-finger hands"; thumb CMC joint explicitly named) | dronexl-2025-neo-price; 1x-2026-neos-hands |
| actuation | tendon-remote ("1X Tendon Drive at low gear ratios of approximately 5:1 to 15:1"; motors located in the forearm, not the hand, pulling tendons through the wrist) | 1x-2026-neos-hands; forbes-2026-neo-hands |
| backdrivable | yes ("All 25 degrees of freedom...are natively force-controlled and fully backdrivable"; "extremely low gear ratios...allow external impacts to safely backdrive the fingers") | 1x-2026-neos-hands |
| joint_torque_sensing | unclear — force sensing is attributed to "force transparency" through the backdrivable low-ratio tendon transmission plus fingertip tactile sensing, not to a stated dedicated joint torque sensor | 1x-2026-neos-hands |
| fingertip_force_n | 45 ("distal flexion forces up to 45N") | 1x-2026-neos-hands |
| payload_kg | unclear — a "20-pound kettlebell" lift is described as a demonstrated capability of the hand/robot, not a rated payload spec, so not used as a numeric value | forbes-2026-neo-hands |
| mass_g | unclear — no source found states hand mass; explicitly absent from both the 1x.tech hands page and follow-up press coverage | 1x-2026-neos-hands; forbes-2026-neo-hands |
| repeatability_mm | 0.2 ("±0.2 mm positioning accuracy") | 1x-2026-neos-hands |
| control_freq_hz | unclear — the only frequency figure found (~5 Hz) is stated for the Redwood AI policy model's inference rate, not the hand's joint servo control loop, and was not used here | 1x-2026-redwood-ai; therobotreport-2026-redwood |
| comms | unclear — no communication protocol (CAN/EtherCAT/USB/etc.) for the hand-to-body link is stated in any source found | — |
| tactile_present | yes ("rich, high-resolution tactile sensing across the fingertips and surfaces") | 1x-2026-neos-hands |
| tactile_type | unclear — sensing measurands (normal force, contact location, shear) are stated; the underlying sensor technology (vision-based/resistive/capacitive/barometric/magnetic) is never named | 1x-2026-neos-hands |
| tactile_coverage | fingertip+phalanx ("tactile skin on all fingertips and contact surfaces"; "sensing across the fingertips and surfaces") — coverage beyond the fingertip is implied by "surfaces"/"contact surfaces" language | 1x-2026-neos-hands; forbes-2026-neo-hands |
| tactile_taxels | unclear — no taxel/channel count disclosed in any source found | — |
| price_usd | unclear — NEO's $20,000 (or $499/mo) price is for the whole humanoid robot, not the hand; no hand-only price found; per task instructions the robot price is NOT recorded here | dronexl-2025-neo-price |
| price_year | unclear (mandatory field left unclear because price_usd is unclear) | — |
| open_cad_bom | no — no mechanical files, BOM, or manufacturing drawings found; hand described as "built end-to-end in-house" and proprietary | 1x-2026-neos-hands |
| sim_model_mjcf | no — no public MJCF model found on 1x.tech, GitHub, or MuJoCo Menagerie | — |
| sim_model_urdf | no — no public URDF model found | — |
| menagerie_dir | none (checked local `mujoco_menagerie/` — no directory for this hand) | — |
| notes | see above | — |

## Sources
- `1x-2026-neos-hands` — 1X Technologies, "NEO's Hands | An API to the Physical World" (2026-07-09). Type: product-page. URL: https://www.1x.tech/discover/neos-hands. Verified: yes (fetched successfully).
- `1x-2025-neo-home-robot` — 1X Technologies, "NEO Home Robot" product page. Type: product-page. URL: https://www.1x.tech/discover/neo-home-robot. Verified: yes (fetched successfully).
- `1x-2026-redwood-ai` — 1X Technologies, "Redwood AI" product/discover page. Type: product-page. URL: https://www.1x.tech/discover/redwood-ai. Verified: yes (fetched successfully).
- `therobotreport-2026-redwood` — The Robot Report, "1X's NEO humanoid gains autonomy with new Redwood AI model." Type: individual-paper (tech trade press). URL: https://www.therobotreport.com/1xs-neo-humanoid-gains-autonomy-with-new-redwood-ai-model/. Verified: no (WebSearch snippet only, not independently WebFetched). Not used to solely support any numeric cell.
- `dronexl-2025-neo-price` — DroneXL, "1X's $20,000 NEO Humanoid Robot Launches With A Catch: It Needs Humans To Do Your Chores" (2025-10-29). Type: product-page (press). URL: https://dronexl.co/2025/10/29/1xs-neo-humanoid-robot-launches-chores/. Verified: no (WebSearch snippet only). Used only for the earlier "22-degree of freedom five-finger hands" phrase and robot-price context, never for a hand-only numeric field.
- `forbes-2026-neo-hands` — Forbes (John Koetsier), "Human-Level Hands? 1X Just Gave Humanoid Robot Neo Something Close" (2026-07-09). Type: individual-paper (tech journalism). URL: https://www.forbes.com/sites/johnkoetsier/2026/07/09/human-level-hands-1x-just-gave-humanoid-robot-neo-something-close/. Verified: yes (fetched successfully).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| imitation-teleop | Redwood AI is "trained on data collected from real-world sessions using 1X's earlier EVE and current NEO robots, including human teleoperation"; "Expert Mode" lets a remote human operator complete a task and "that session feeds directly into Redwood AI" — this is explicitly the hand's manipulation-policy training pipeline, not a generic company statement | 1x-2026-redwood-ai; therobotreport-2026-redwood | 1X Technologies (Redwood AI model, run on NEO's embedded compute, ~160M parameters, ~5 Hz) |
| VLA/foundation | Redwood is described as "a vision-language transformer tailored for the humanoid form factor," fusing "pre-trained language embeddings, vision tokens from a pre-trained vision transformer, and proprioception embeddings from a sequence of joint positions and joint applied forces" to drive mobile bimanual manipulation | 1x-2026-redwood-ai; therobotreport-2026-redwood | 1X Technologies |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "folding laundry, organizing shelves, and tidying spaces" | deformable | 1x-2025-neo-home-robot |
| "picking grapes off their stems" / "pick up a screw on the floor" / "install a light bulb" | grasping | forbes-2026-neo-hands |
| "lift a 20-pound kettlebell" | grasping | forbes-2026-neo-hands |
| "recognize objects in cluttered spaces, and choose the appropriate hand dynamically based on the task" (bimanual manipulation) | bimanual | therobotreport-2026-redwood |

## Conflicts noted
- **DoF count / hardware generation**: Press covering NEO's October 2025 consumer launch describes "22-degree of freedom five-finger hands" (44 across both hands) — `dronexl-2025-neo-price`. The 1x.tech "NEO's Hands" announcement dated 2026-07-09 instead describes "25 Degree of Freedom (DOF), tendon-driven hands," broken down as "22 fully actuated DoF in the fingers and palm, plus 3 at the wrist" — `1x-2026-neos-hands`; `forbes-2026-neo-hands`. It is not clear from any source whether this is (a) the same 22-in-hand DoF count with 3 wrist DoF newly counted in, (b) a genuine hardware redesign shipping to later units, or (c) a retrofit to the original consumer hand. Because the generation cannot be confidently identified, `n_dof` and `n_doa` are recorded as `unclear` rather than picking one figure.
- **n_dof vs n_doa convention**: No source distinguishes joints-before-coupling from independently-actuated joints; all coverage uses "DoF" to mean simultaneously "joint" and "actuated axis" (e.g. "all of them actuated"). Per the required convention this is not sufficient evidence to populate either field with a number — both left `unclear`.
- **Control frequency**: The only Hz figure found in reporting (~5 Hz) belongs explicitly to the Redwood AI policy/inference loop (`1x-2026-redwood-ai`, `therobotreport-2026-redwood`), not to the hand's low-level joint/tendon servo control rate. Conflating the two would misrepresent an AI model's decision rate as a hardware control-loop rate — flagged and not used for `control_freq_hz`.
- **Price**: NEO's robot price is reported consistently as $20,000 outright or $499/month subscription (both + $200 deposit) across `dronexl-2025-neo-price` and other press. This is a whole-robot price and, per task scope, is deliberately excluded from `price_usd` (left `unclear`) rather than misattributed to the hand alone.
