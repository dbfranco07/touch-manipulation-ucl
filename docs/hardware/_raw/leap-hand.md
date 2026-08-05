---
hand_name: LEAP Hand
manufacturer: Carnegie Mellon University (open-source design; component kits distributed via ROBOTIS)
year_introduced: 2023
hand_class: fully-actuated-rigid
n_dof: 16
n_doa: 16
n_fingers: 4
actuation: servo
backdrivable: unclear
joint_torque_sensing: yes (indirect — motors support current control / current-based position control and report current joint position, velocity, and torque via Dynamixel motor current; no dedicated torque sensor)
fingertip_force_n: 19.5 (pull-out/grip strength test, Table III; not a per-fingertip rated force spec)
payload_kg: unclear
mass_g: 595
repeatability_mm: unclear
control_freq_hz: unclear
comms: USB via U2D2 controller, DYNAMIXEL Protocol 2.0 (RS485/TTL to servos), ROS / Python / C++ APIs
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: unclear
price_usd: 2000
price_year: 2023
open_cad_bom: yes
sim_model_mjcf: TBD-local
sim_model_urdf: yes
menagerie_dir: TBD-local
primary_citation: shaw-2023-leap
spec_source_keys: shaw-2023-leap; leaphand-2023-v1website; robotis-2026-bundle
notes: "LEAP Hand v1 is a 4-finger, 16-DOF (16 direct-driven Dynamixel servos, 1 per joint) anthropomorphic hand from CMU (Shaw, Agarwal, Pathak), RSS 2023 / arXiv 2309.06440. Novel universal abduction-adduction MCP mechanism retains all DoF in all finger positions (unlike Allegro or the paper's own LEAP-C baseline). Built from off-the-shelf Robotis plastic brackets + Dynamixel XC330-M288-T servos + 3D-printed (PLA/Ninjaflex) palm, fingertips, spacers; assembled in ~4 hours with a ~$200 FDM printer. Endurance test: held a 2 kg weight on one fingertip for 1 hour with <0.05 rad joint error; ran continuously for 1 hr grasp-ungrasp cycling vs. Allegro Hand failing after 15 min. No tactile sensing in v1 — paper explicitly lists low-cost touch sensors as future work (this was later addressed in a v2/tactile follow-up, not covered here). A separate, distinct hardware iteration, 'LEAP Hand v2' (2025, RSS), is a different ~8-DOF $200 hybrid rigid-soft hand — NOT profiled in this file, which covers v1 only."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | LEAP Hand | shaw-2023-leap |
| manufacturer | Carnegie Mellon University (Shaw, Agarwal, Pathak); kits via ROBOTIS | shaw-2023-leap; robotis-2026-bundle |
| year_introduced | 2023 (RSS 2023 / arXiv Sept 2023) | shaw-2023-leap |
| hand_class | fully-actuated-rigid (direct-driven, one motor per joint, rigid links) | shaw-2023-leap |
| n_dof | 16 | shaw-2023-leap |
| n_doa | 16 (fully direct-driven, no underactuation) | shaw-2023-leap |
| n_fingers | 4 | shaw-2023-leap |
| actuation | servo (Dynamixel XC330-M288-T, geared coreless DC servos) | shaw-2023-leap; robotis-2026-bundle |
| joint_torque_sensing | current-based torque/position control mode; joint position, velocity, torque returned from motors | shaw-2023-leap |
| fingertip_force_n | 19.5 N (pull-out force / grip strength test, Table III) | shaw-2023-leap |
| mass_g | 595 g (4-finger hand) | shaw-2023-leap |
| comms | USB + U2D2 controller, DYNAMIXEL Protocol 2.0, ROS/Python/C++ | shaw-2023-leap; robotis-2026-bundle (XC330 datasheet: protocol 2.0, 9600bps-4Mbps) |
| tactile_present | no (future work item, not implemented in v1) | shaw-2023-leap |
| price_usd | 2000 USD (assembled cost, off-the-shelf + 3D-printed parts) | shaw-2023-leap |
| price_year | 2023 | shaw-2023-leap |
| open_cad_bom | yes — released URDF, 3D CAD files, assembly instructions, BOM | shaw-2023-leap; leaphand-2023-v1website |
| sim_model_urdf | yes — URDF released; Isaac Gym / Isaac Lab / PyBullet sim environments released | shaw-2023-leap; leaphand-2023-v1website |

## Sources
- `shaw-2023-leap` — Kenneth Shaw, Ananye Agarwal, Deepak Pathak, "LEAP Hand: Low-Cost, Efficient, and Anthropomorphic Hand for Robot Learning," Robotics: Science and Systems (RSS) 2023 / arXiv:2309.06440. Type: individual-paper. URL: https://arxiv.org/abs/2309.06440 (also https://www.roboticsproceedings.org/rss19/p089.pdf). Verified: yes (fetched full PDF text, RSS 2023 proceedings, CMU affiliation confirmed).
- `leaphand-2023-v1website` — LEAP Hand v1 project/manufacturer page (Shaw, Agarwal, Pathak, CMU). Type: product-page. URL: https://v1.leaphand.com/ (canonical https://leaphand.com/ redirects here). Verified: yes (fetched, returned readable content: cost, assembly time, URDF/Isaac Gym/Isaac Lab availability). Note: https://leap-hand.github.io/ (cited in-paper as the project site) resolves but returns an empty/JS-rendered shell to the fetch tool — not usable as a text source here.
- `robotis-2026-bundle` — ROBOTIS US, "LEAP Hand Bundle (XC330)" product listing. Type: datasheet/product-page. URL: https://www.robotis.us/leap-hand-bundle-xc330/. Verified: yes (fetched, returned price, servo count/model, weight of shipped kit).
- `robotis-2026-xc330-datasheet` — ROBOTIS e-Manual, "XC330-M288-T" servo datasheet. Type: datasheet. URL: https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/. Verified: yes (fetched, returned stall torque, no-load speed, weight, protocol/baud rate).
- `roboticscenter-2026-leapv1kit` — SVRC/Robotics Center store listing for "LEAP Hand v1 Assembly Kit (XC330 Bundle)." Type: product-page. URL: https://www.roboticscenter.ai/store/product/leaphand-v1-kit. Verified: no (found via search snippet only; not independently fetched/confirmed in this pass).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| imitation-teleop | Manus Meta VR-glove teleoperation and Robotic Telekinesis-style human-to-robot retargeting (energy-function keyvector mapping) used to compare LEAP Hand vs. Allegro on 10 teleoperated tasks (Table IV) | shaw-2023-leap | individual-paper |
| imitation-human-video | Behavior cloning via VideoDex: policy pretrained on Epic-Kitchens internet video, fine-tuned with ~100 teleoperated demos, evaluated on 7 tasks x train/test (Table VI) | shaw-2023-leap | individual-paper |
| RL-sim2real | Blind in-hand cube rotation: GRU policy trained with PPO + BPTT in Isaac Gym, transferred zero-shot to real LEAP Hand (Sec. VI-D) | shaw-2023-leap | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| Pickup Dice Toy | grasping | shaw-2023-leap |
| Pickup Dino Doll | grasping | shaw-2023-leap |
| Box Rotation | in-hand-reorientation | shaw-2023-leap |
| Scissor Pickup | grasping | shaw-2023-leap |
| Cup Stack | other | shaw-2023-leap |
| Two Cup Stacking | other | shaw-2023-leap |
| Pour Cubes in Plate | other | shaw-2023-leap |
| Cup Into Plate | other | shaw-2023-leap |
| Open Drawer | other | shaw-2023-leap |
| Open Drawer & Pick | other | shaw-2023-leap |
| blind in-hand rotation of a cube (sim2real) | in-hand-reorientation | shaw-2023-leap |
| Drill Trigger Press (grasping/perturbation test, Table V) | tool-use | shaw-2023-leap |
| Pick / Rotate / Open / Cover / Uncover / Place / Push (VideoDex behavior-cloning tasks, Table VI) | grasping (Pick/Place/Push/Cover/Uncover), in-hand-reorientation (Rotate), other (Open) | shaw-2023-leap |

## Conflicts noted
- **Price**: `shaw-2023-leap` states the fully assembled LEAP Hand costs **2000 USD** (2023). `robotis-2026-bundle` lists the current (2026) unassembled parts bundle (16x XC330 servos, brackets, U2D2, power hub — excludes 3D-printed parts and misc. hardware) at **$1,796.87 USD**. These are not strictly the same bundle of goods (assembled vs. kit, 2023 vs. current pricing) so both values are recorded rather than reconciled.
- No other numeric conflicts found between the two independently fetched sources (`shaw-2023-leap` and the ROBOTIS product/datasheet pages); the ROBOTIS pages corroborate rather than contradict the paper's servo model, DOF-implied servo count (16), and general hardware description.
