---
hand_name: DexHand (V1.0, community iterations to V2.x)
manufacturer: The Robot Studio (original design, Rob Knight); build/software maintained by IoT Design Shop (Trent Shumay)
year_introduced: 2022
hand_class: tendon-driven
n_dof: 24 (URDF revolute joints: 21 finger/thumb + 3 wrist — kinematic DOF; see conflict below)
n_doa: 19 (16 micro-servos for fingers/thumb + 2 wrist flex/ext servos + 1 optional axial wrist-rotation servo, per originating README)
n_fingers: 5
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: unclear
mass_g: unclear
repeatability_mm: unclear
control_freq_hz: unclear
comms: USB serial (direct text command protocol) and Bluetooth Low Energy (BLE streaming + UART service), via Arduino Nano RP2040 Connect firmware; ROS 2 (Humble) packages for description/gesture control/serial bridge
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: unclear
price_usd: 300
price_year: 2022
open_cad_bom: yes
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: unclear
spec_source_keys: robotstudio-2022-v1readme; dexhand-2024-website; dexhand-2024-about; dexhand-2024-license; iotdesignshop-2024-ros2meta; iotdesignshop-2024-ble; iotdesignshop-2024-urdf; iotdesignshop-2024-mechbuild; humanoidguide-2026-dexhandv23; therobotstudio-2026-home
notes: "No substitution was needed — DexHand (dexhand.org) is real, live, and has enough independently-checkable primary material (originating GitHub repo with BOM/README, an official URDF with joint definitions, and firmware source listing actual servo indices) to fill most structural fields with real values. HOWEVER: there is NO academic paper (arXiv/IEEE) describing DexHand — primary_citation is left unclear/none; the closest thing to an 'originating paper' is the GitHub repo README at github.com/TheRobotStudio/V1.0-Dexhand (source key robotstudio-2022-v1readme), which is a hardware-build writeup, not a publication. No downstream academic paper using DexHand was found via search, and none of the 7 given survey papers were confirmed (via search/fetch) to discuss it by name — the tactile-sensor survey GitHub repo link given in the task (github.com/terryum/survey-robot-hand-tactile-sensor) returned HTTP 404 (dead). IMPORTANT NAMING COLLISION: 'DexHand' (this hand, dexhand.org / The Robot Studio, open-source, tendon-driven, ~$300 BOM) is a DIFFERENT product from 'DexHand021' by the commercial vendor DexRobot (dexrobot.com), a 19-DOF (12 active/7 passive) cable-driven hand with built-in tactile sensing that appeared in unrelated search results — do not conflate the two in the survey. There also appears to be a newer/commercial 'DexHand V2.3' tier (~$1,500, claimed 5kg payload) referenced only by the third-party aggregator site humanoid.guide and a growbotics.ai listing; this could not be independently verified (growbotics.ai project page did not load real content beyond its homepage) and may not be the same fully-open-source hardware as V1.0 — flagged as low-confidence, not used to fill core V1.0 fields. mass_g and payload_kg were left unclear because the only numbers found (humanoid.guide's hedged '~700-1,000g' and 5kg payload for 'V2.3') read as inferred/estimated rather than measured, and the official URDF mesh masses sum to ~4.36kg total but include what is almost certainly a non-hand forearm/mounting link (one single link mass component is 2.275kg, larger than the entire hand is expected to weigh) — neither number was trustworthy enough to assert as fact."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | DexHand | dexhand-2024-website; robotstudio-2022-v1readme |
| manufacturer | The Robot Studio (Rob Knight), original design; IoT Design Shop (Trent Shumay), community build/software maintenance | dexhand-2024-about; robotstudio-2022-v1readme; iotdesignshop-2024-ble |
| year_introduced | 2022 (GitHub repo TheRobotStudio/V1.0-Dexhand created 2022-10-26, per GitHub API) | robotstudio-2022-v1readme |
| hand_class | tendon-driven (micro-servos in forearm drive finger joints via kite/fishing-line tendons routed through the palm/forearm) | robotstudio-2022-v1readme |
| n_dof | 24 revolute joints in official URDF (index/middle/ring/pinky: 4 each = 16; thumb: 5; wrist: 3) — counted directly from dexhand-right.urdf | iotdesignshop-2024-urdf |
| n_doa | 19 powered joints stated in originating README: "biggest cost item are the 16 slim micro-servos that drive the fingers and thumb... 2 standard micro servos are needed for wrist flexion and extension... 1 standard servo needed for axial wrist rotation (optional)" = 16+2+1 | robotstudio-2022-v1readme |
| n_fingers | 5 (thumb + 4 fingers, confirmed by URDF joint names index/middle/ring/pinky/thumb) | iotdesignshop-2024-urdf |
| actuation | tendon-remote: micro-servos mounted in the forearm pull tendons (fishing/kite line) routed to fingertips; 2-3 additional servos actuate the wrist directly | robotstudio-2022-v1readme |
| comms | USB serial direct-control command set (e.g. `set:<servonum>:<angle>`) and Bluetooth LE streaming + UART service, running on Arduino Nano RP2040 Connect firmware; ROS 2 Humble packages (dexhand_description, dexhand_gesture_controller, dexhand_usb_serial) for higher-level control | iotdesignshop-2024-ble; iotdesignshop-2024-ros2meta |
| tactile_present | no — no tactile/force sensors mentioned in any official repo, README, or firmware command set; independently, humanoid.guide lists "No built-in tactile/force sensors" | robotstudio-2022-v1readme; iotdesignshop-2024-ble; humanoidguide-2026-dexhandv23 |
| price_usd | ~300 USD in components (excludes 3D-printer access), stated twice in the originating README: "additional total cost of components required for the hand around $300 USD" and "the hand uses less than 300 USD of components" | robotstudio-2022-v1readme |
| price_year | 2022 (repo creation date, contemporaneous with the README's cost claim) | robotstudio-2022-v1readme |
| open_cad_bom | yes — parasolid-level CAD freely published on Onshape (cad.onshape.com/documents/16c809d35214bd31c5b0324f/...), STL files on GitHub, itemized BOM (servo models, bearings, fasteners, tendon line) with vendor links in the README | robotstudio-2022-v1readme |
| license | CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International) | dexhand-2024-license; robotstudio-2022-v1readme; iotdesignshop-2024-ble |

## Sources
- `robotstudio-2022-v1readme` — The Robot Studio (Rob Knight), "V1.0-Dexhand" GitHub repository README ("The build files for the Dexhand"). Type: product-page (originating hardware-project README, closest thing to a spec sheet; not a paper). URL: https://github.com/TheRobotStudio/V1.0-Dexhand. Verified: yes (fetched raw README via raw.githubusercontent.com, returned full BOM/servo/cost/license text; confirmed repo metadata via GitHub API: created_at 2022-10-26, 547 stars/100 forks per WebFetch of the repo page).
- `dexhand-2024-website` — DexHand project homepage. Type: product-page. URL: https://www.dexhand.org/. Verified: yes (fetched, returned project description, licensing note, BLE comms mention). Note: the bare domain https://dexhand.org (no www) failed to connect (ECONNREFUSED) during this research — only the https://www. prefixed URL was confirmed live.
- `dexhand-2024-about` — DexHand "About" page. Type: product-page. URL: https://www.dexhand.org/about/. Verified: yes (fetched, returned attribution to Rob Knight / The Robot Studio and Trent Shumay / IoT Design Shop, project goals).
- `dexhand-2024-license` — DexHand "License" page. Type: product-page. URL: https://www.dexhand.org/license/. Verified: yes (fetched, returned CC BY-NC-SA 4.0 text and non-commercial restriction).
- `iotdesignshop-2024-mechbuild` — IoT Design Shop, "dexhand-mechanical-build" GitHub repo (mechanical/BOM/instructional materials, build wiki). Type: product-page. URL: https://github.com/iotdesignshop/dexhand-mechanical-build. Verified: yes (fetched README and repo file listing via GitHub API; wiki sub-pages loaded but returned mostly TBD/placeholder content at fetch time).
- `iotdesignshop-2024-ros2meta` — IoT Design Shop, "dexhand_ros2_meta" GitHub repo README (ROS 2 Humble metapackage: description, gesture controller, USB-serial bridge, LLM control, MANUS VR glove support). Type: product-page. URL: https://github.com/iotdesignshop/dexhand_ros2_meta. Verified: yes (fetched full raw README, ~13.8KB, confirms ROS 2 Humble/Ubuntu 22.04 target, USB-serial + BLE hardware bridge, no tactile-sensing package present).
- `iotdesignshop-2024-ble` — IoT Design Shop, "dexhand-ble" GitHub repo README (Arduino RP2040 firmware + Python MediaPipe demo). Type: product-page. URL: https://github.com/iotdesignshop/dexhand-ble. Verified: yes (fetched raw README; contains explicit servo index table [0-17, 18 servos wired in default firmware] and attribution to TheRobotStudio/V1.0-Dexhand as the originating mechanical design).
- `iotdesignshop-2024-urdf` — IoT Design Shop, "dexhand_description" GitHub repo, file `urdf/dexhand-right.urdf`. Type: product-page (CAD/simulation artifact, not a written spec doc). URL: https://raw.githubusercontent.com/iotdesignshop/dexhand_description/main/urdf/dexhand-right.urdf. Verified: yes (fetched raw URDF XML directly via curl, parsed joint and mass tags programmatically: 24 revolute joints + 5 fixed joints; summed link masses = 4.356 kg, judged unreliable as a whole-hand mass figure — see notes).
- `humanoidguide-2026-dexhandv23` — Humanoid.guide, "Robot Studio DexHand V2.3 – High-Performance Robotic Hand" product aggregator listing. Type: product-page (third-party aggregator, not manufacturer-authored; uses hedged/inferred language like "Assumed human-hand scale"). URL: https://humanoid.guide/product/dexhand-v2-3/. Verified: yes (fetched, returned listing with 19 DOF, ~700-1,000g mass, 5kg payload, $1,500 price, no tactile sensing — all flagged low-confidence in notes due to aggregator's own hedging language).
- `therobotstudio-2026-home` — The Robot Studio homepage. Type: product-page. URL: https://www.therobotstudio.com/. Verified: yes (fetched, corroborates 19 powered DOF and ~$300 component cost for the open-source hand; a sub-path https://www.therobotstudio.com/dexhand returned HTTP 404 and was not usable).
- `terryum-tactile-survey-DEAD` — GitHub repo listed in task instructions as a survey candidate. Type: survey. URL: https://github.com/terryum/survey-robot-hand-tactile-sensor. Verified: no (returned HTTP 404 — repository does not exist / was removed; not usable as a source and not cited for any field).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
(none found — no academic paper uses or evaluates DexHand with any learning method; only hobbyist/demo software was found: an LLM (GPT-4) novelty-control demo and a MediaPipe hand-tracking teleoperation demo, neither of which is a research method with reported results)

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "fist, peace, horns, shaka" (preset gesture poses, demo/animation only, not a manipulation task) | other | iotdesignshop-2024-ros2meta |
| MediaPipe webcam hand-tracking teleoperation demo (mirrors user's hand pose, no object manipulation reported) | other | iotdesignshop-2024-ble |

## Conflicts noted
- **n_doa / "DOF" count**: `robotstudio-2022-v1readme` (originating README) itemizes 16 finger/thumb micro-servos + 2 wrist flex/ext servos + 1 optional axial-rotation servo = **19 powered joints**, matching the "19 powered degrees of freedom" figure independently repeated by `therobotstudio-2026-home` and `humanoidguide-2026-dexhandv23`. However, `iotdesignshop-2024-ble` (firmware source) only wires up **18 servo indices (0-17)** in the default Arduino firmware's servo table — the 19th (optional axial wrist-rotation) servo is explicitly called "optional" in the README and appears to be omitted from the shipped firmware config. Not a true contradiction (optional component), but recorded because the two sources give different counts (19 vs. 18) for what is nominally the same spec.
- **n_dof (kinematic) vs. n_doa (powered)**: The official URDF (`iotdesignshop-2024-urdf`) defines **24 revolute joints** (21 across the 5 fingers/thumb + 3 at the wrist), noticeably more than the 19 powered servos reported in the README. This is consistent with an underactuated tendon-driven design (one servo can drive coupled motion across multiple URDF joints, e.g. a finger's knuckle/pitch/tip joints sharing one tendon-actuated DOF) but no source explicitly states the coupling/gear map, so both the 24-joint (kinematic) and 19-servo (actuated) counts are reported rather than reconciled into a single number.
- **mass_g**: `humanoidguide-2026-dexhandv23` (third-party aggregator, hedged language) states "~700-1,000 g." The official URDF (`iotdesignshop-2024-urdf`) link masses sum to **4,356 g**, but this total includes at least one implausibly heavy single link (2,275 g) that is almost certainly a forearm/mounting/placeholder collision body rather than actual hand mass. Neither figure was judged reliable enough to record in the `mass_g` field; both are logged here instead.
- **payload_kg / price_usd (V1.0 vs. "V2.3")**: `robotstudio-2022-v1readme` gives the open-source V1.0 hand a component cost of **~$300 USD** with no stated payload figure. `humanoidguide-2026-dexhandv23` separately lists a "DexHand V2.3" tier at **$1,500 USD** with a claimed **5 kg payload** — it is unclear from available sources whether V2.3 is a fully open-source evolution of the same hand or a separate, partially-commercial product tier; this could not be resolved with the sources found, so the $1,500/5kg figures were NOT used to fill the core price_usd/payload_kg fields (which describe V1.0) and are flagged here instead.
