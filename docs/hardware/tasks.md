# Tasks by hand

Hand x `task_category` matrix. `task_category` values are the coding-schema §E
vocabulary: `grasping`, `in-hand-reorientation`, `tool-use`, `bimanual`, `deformable`,
`assembly`, `other`. Counts are the number of distinct raw task rows (from the per-hand
detail lists below) assigned to that category; a single stub row that named multiple
categories was split into separate rows before counting, so the grouping is auditable
against the raw phrasing below rather than taken on faith.

`—` = no task recorded in that cell.

## Matrix (task-row counts)

| Hand | grasping | in-hand-reorientation | tool-use | bimanual | deformable | assembly | other |
|---|---|---|---|---|---|---|---|
| BarrettHand BH8-282 | 2 | — | — | — | — | — | — |
| DexHand | — | — | — | — | — | — | 2 |
| Franka Hand | — | — | — | — | — | — | — |
| Inspire RH56 | 1 | — | — | — | — | 1 | — |
| LEAP Hand | 8 | 3 | 1 | — | — | — | 7 |
| ORCA Hand | 3 | 1 | 3 | — | — | — | 2 |
| Ability Hand (PSYONIC) | 1 | — | — | — | — | — | — |
| Robotiq 2F-85 | — | — | — | — | — | — | — |
| RUKA | 2 | 1 | — | 1 | — | — | — |
| Schunk SVH | 1 | — | 1 | — | — | — | — |
| Shadow DEX-EE | 1 | 1 | 1 | — | — | 2 | — |
| Shadow Dexterous Hand | — | 2 | — | — | — | — | — |
| Sharpa Wave | — | — | — | — | — | — | — |
| Aero Hand Open (TetherIA) | 1 | — | — | — | — | — | — |
| Wonik Allegro Hand | 2 | 3 | 2 | — | — | 2 | 1 |

Column totals across all 15 hands: grasping 22, other 12, in-hand-reorientation 11,
tool-use 8, assembly 5, bimanual 1, deformable 0.

No hand in this dataset has a task recorded under `deformable`. `bimanual` has exactly
one entry, and it belongs to RUKA-v2 (the *successor* hand), not the original RUKA row it
is attached to — see that hand's detail list below for the caveat.

## Per-hand raw task lists

### BarrettHand BH8-282
| Raw task phrase | Category | Source |
|---|---|---|
| "Grasping 2-4 objects in single attempts" (OPO protocol) | grasping | chen-2025-benchmarking-multiobject |
| "Picking and transferring 5-10 objects across multiple rounds" (APT protocol) | grasping | chen-2025-benchmarking-multiobject |

### DexHand
| Raw task phrase | Category | Source |
|---|---|---|
| "fist, peace, horns, shaka" (preset gesture poses, demo/animation only, not a manipulation task) | other | iotdesignshop-2024-ros2meta |
| MediaPipe webcam hand-tracking teleoperation demo (mirrors user's hand pose, no object manipulation reported) | other | iotdesignshop-2024-ble |

### Franka Hand
No tasks recorded — hardware-only stub, no learning-method or task-evaluation paper
opened in this pass.

### Inspire RH56
| Raw task phrase | Category | Source |
|---|---|---|
| peg-in-hole insertion (65% success) | assembly | tan-2026-rh56dfx-characterization |
| grasping trials across diverse objects / 15 diverse items (87% success, 300 grasps tested) | grasping | tan-2026-rh56dfx-characterization |

### LEAP Hand
| Raw task phrase | Category | Source |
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
| Pick (VideoDex behavior-cloning task, Table VI) | grasping | shaw-2023-leap |
| Place (VideoDex behavior-cloning task, Table VI) | grasping | shaw-2023-leap |
| Push (VideoDex behavior-cloning task, Table VI) | grasping | shaw-2023-leap |
| Cover (VideoDex behavior-cloning task, Table VI) | grasping | shaw-2023-leap |
| Uncover (VideoDex behavior-cloning task, Table VI) | grasping | shaw-2023-leap |
| Rotate (VideoDex behavior-cloning task, Table VI) | in-hand-reorientation | shaw-2023-leap |
| Open (VideoDex behavior-cloning task, Table VI) | other | shaw-2023-leap |

Note: the originating stub listed the seven VideoDex sub-tasks (Pick / Rotate / Open /
Cover / Uncover / Place / Push) as a single compound row with a parenthetical category
split ("grasping (Pick/Place/Push/Cover/Uncover), in-hand-reorientation (Rotate), other
(Open)"). Per the merge instruction to split multi-category rows, that compound row is
expanded into the seven individual rows above; the matrix counts above reflect the split.

### ORCA Hand
| Raw task phrase | Category | Source |
|---|---|---|
| in-hand ball reorientation (zero-shot RL sim2real) | in-hand-reorientation | christoph-2025-orca |
| self-resetting pick-and-place (imitation learning, diffusion transformer) | grasping | christoph-2025-orca |
| pen writing | tool-use | christoph-2025-orca |
| jar opening (Nutella cap) | tool-use | christoph-2025-orca |
| liquid pouring (50 ml between cups) | other | christoph-2025-orca |
| drill use / trigger press | tool-use | christoph-2025-orca |
| fidget-spinner spinning | other | christoph-2025-orca |
| cube stacking | grasping | christoph-2025-orca |
| plush-toy / ball / paper grasping | grasping | christoph-2025-orca |

### Ability Hand (PSYONIC)
| Raw task phrase | Category | Source |
|---|---|---|
| "zero-shot transfer of our learned policies to a real-world PSYONIC Ability Hand, with a 90% success rate across objects" (dexterous grasping) | grasping | shi-2025-adaptive-grasp |

### Robotiq 2F-85
No task rows recorded — no primary paper was individually opened in the originating
research pass to extract raw task phrasing (see `learning-methods.md` for the five
uncoded leads via `emergentmind-2026-2f85-overview`).

### RUKA
| Raw task phrase | Category | Source |
|---|---|---|
| "cube flipping" (autonomous policy, 80% success, per secondary summary) | in-hand-reorientation | zorin-2025-ruka (via alphaxiv summary) |
| "bread pick-and-drop" (autonomous policy, 60% success, per secondary summary) | grasping | zorin-2025-ruka (via alphaxiv summary) |
| teleoperated dexterous tasks via MANUS glove / Oculus | grasping | zorin-2025-ruka |
| bimanual and single-arm teleoperation across 13 dexterous tasks (RUKA-v2 successor, not original RUKA) | bimanual | liu-2026-rukav2 |

Note: the fourth row belongs to RUKA-v2, the successor hand, not the original RUKA
profiled in this stub/row — retained here because the originating stub recorded it
against RUKA, but it should not be read as an original-RUKA capability.

### Schunk SVH
| Raw task phrase | Category | Source |
|---|---|---|
| "manipulate a tweezer-like tool to grasp objects" (spheres, cubes, cylinders, tetrahedra, and daily objects such as vitamin bottles, tape, binder clips) | tool-use | xu-2025-svh |
| executes 14 of 16 Cutkosky grasps; reliably grasps 20 different household objects | grasping | ruehl-2014-svh |

### Shadow DEX-EE
| Raw task phrase | Category | Source |
|---|---|---|
| "cube reorientation" (real-world success 97%, sim >98%) | in-hand-reorientation | deepmind-2024-demostart |
| "lifting" a plug (real-world success 97%) | grasping | deepmind-2024-demostart |
| "plug-socket insertion" (real-world success 64%) | assembly | deepmind-2024-demostart |
| "nut and bolt threading" / bolt tightening (simulation only, 99.8%) | assembly | deepmind-2024-demostart |
| "screwdriver in cup" / tool tidying (simulation only, 98.6%) | tool-use | deepmind-2024-demostart |

### Shadow Dexterous Hand (E series)
| Raw task phrase | Category | Source |
|---|---|---|
| "in-hand manipulation" — reorienting a block or octagonal prism to a target orientation while held in-hand, tracked via motion capture + RGB cameras | in-hand-reorientation | andrychowicz-2018-inhand |
| "solve a Rubik's cube" — face rotations and cube reorientation ("flips") to reach a solved state per Kociemba's algorithm | in-hand-reorientation | openai-2019-rubiks |

### Sharpa Wave
No task rows recorded — no specific reported task/trial found in vendor/press material
beyond generic "grasping, manipulating, and tool use" marketing language.

### Aero Hand Open (TetherIA)
| Raw task phrase | Category | Source |
|---|---|---|
| "opens soda can like humans" (demo video, not a formal evaluation) | grasping | interestingengineering-2026-aero-hand-soda-can (unverified — see `sources.md`) |

### Wonik Allegro Hand (V4)
| Raw task phrase | Category | Source |
|---|---|---|
| "rotate ... objects with diverse sizes, shapes, and weights" around the z-axis, in-hand | in-hand-reorientation | qi-2022-hora |
| "pick and place" (foam brick, Pringles can, Spam box) | grasping | handa-2020-dexpilot |
| "block stacking" (large/medium/small) | assembly | handa-2020-dexpilot |
| "pouring beads" | other | handa-2020-dexpilot |
| "opening jar" / "container opening" (twist/pull/push) | tool-use | handa-2020-dexpilot |
| "brick gaiting" (in-hand rotation) | in-hand-reorientation | handa-2020-dexpilot |
| "peg-in-hole insertion" (NIST task board) | assembly | handa-2020-dexpilot |
| "Relocate" — pick up object, move to target position | grasping | qin-2022-onehand |
| "Flip" — rotate a mug 90 degrees on a table | in-hand-reorientation | qin-2022-onehand |
| "Open Door" — rotate handle and pull to open | tool-use | qin-2022-onehand |
