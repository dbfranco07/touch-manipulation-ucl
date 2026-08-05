# Tasks by hand

Hand x `task_category` matrix for the 25 hands in `hands.csv`. `task_category` values are
the coding-schema §E vocabulary: `grasping`, `in-hand-reorientation`, `tool-use`,
`bimanual`, `deformable`, `assembly`, `other`. Counts are the number of distinct raw task
rows (from the per-hand detail lists below) assigned to that category; a single stub row
that named multiple categories was split into separate rows before counting, so the
grouping is auditable against the raw phrasing below rather than taken on faith.

**Hand names are spelled exactly as in `hands.csv`** so the four aggregate docs can be
diffed against each other mechanically.

`—` = no task recorded in that cell.

## Matrix (task-row counts)

| Hand | grasping | in-hand-reorientation | tool-use | bimanual | deformable | assembly | other |
|---|---|---|---|---|---|---|---|
| 1X NEO hand | 2 | — | — | 1 | 1 | — | — |
| Ability Hand | 1 | — | — | — | — | — | — |
| Aero Hand Open | 1 | — | — | — | — | — | — |
| AGILINK OmniHand 3 Ultra-T | — | 1 | — | — | — | — | — |
| BarrettHand BH8-282 | 2 | — | — | — | — | — | — |
| DexHand | — | — | — | — | — | — | 2 |
| Figure 03 Hand | 1 | — | — | — | — | — | 1 |
| Franka Hand | — | — | — | — | — | — | — |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | 1 | — | — | — | — | 1 | — |
| LEAP Hand | 8 | 3 | 1 | — | — | — | 7 |
| Linker Hand L20 | — | — | — | — | — | — | — |
| ORCA Hand | 3 | 1 | 3 | — | — | — | 2 |
| Robot Era XHand1 | — | — | — | 1 | — | 1 | 1 |
| Robotiq 2F-85 | — | — | — | — | — | — | — |
| RUKA | 2 | 1 | — | 1 | — | — | — |
| Shadow DEX-EE | 1 | 1 | 1 | — | — | 2 | — |
| Shadow Dexterous Hand (E series) | — | 2 | — | — | — | — | — |
| Sharpa Wave | — | — | — | — | — | — | — |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | 1 | — | 1 | — | — | — | — |
| Tesla Optimus Gen 3 hand | 1 | — | — | — | 1 | — | 1 |
| Tesollo DG-5F-S (20-DoF) | 1 | 1 | 1 | — | — | — | — |
| Unitree Dex5-1 | — | — | — | — | — | — | — |
| Wonik Allegro Hand (V4) | 2 | 3 | 2 | — | — | 2 | 1 |
| Wonik Allegro Hand V5 | — | — | — | — | — | — | — |
| Wuji Hand 2 | — | — | — | — | — | — | — |

Column totals across all 25 hands: grasping 27, other 15, in-hand-reorientation 13,
tool-use 9, assembly 6, bimanual 3, deformable 2.

### What the expansion changed

**`deformable` moved from 0 to 2 — and both entries are vendor demo footage.** The only
deformable-manipulation evidence anywhere in this dataset is laundry folding, claimed by
Tesla and by 1X, neither with a trial count, a success rate, or a paper. The category
that the field talks about most (cloth, cable, food) still has **zero** measured results
across 25 hands. That is a stronger version of the original finding, not a weakening of it.

**`bimanual` went from 1 to 3, and none of the three is a clean bimanual result.** The
original entry belongs to RUKA-v2, the *successor* hand, not the RUKA row it hangs on. Of
the two additions, 1X NEO's is a vendor description of hand-selection behaviour, and Robot
Era XHand1's is a simulated benchmark task. Bimanual dexterous manipulation remains almost
entirely unevidenced here.

**Seven of the ten new hands recorded no task at all**, and of the eight new task rows,
**six are vendor demos and two are simulation-only** (the Tesollo rows). Not one new hand
contributed a measured, real-hardware task result with a reported success rate. The
grasping column's growth from 22 to 27 is almost entirely marketing language.

The counting convention is worth being explicit about, because it cuts both ways. Vendor
demo phrases *are* counted as task rows (following the original pass, which counted the
Aero Hand's soda-can demo video), so these counts measure **claimed** task coverage, not
demonstrated capability. Where a claim rests on a source that could not be verified at all
— the Wuji Hand 2 case below — it is left out of the counts entirely. Any analysis built
on this matrix should split it by evidence tier before drawing conclusions.

## Per-hand raw task lists

### 1X NEO hand
| Raw task phrase | Category | Source |
|---|---|---|
| "folding laundry, organizing shelves, and tidying spaces" | deformable | 1x-2025-neo-home-robot (vendor marketing) |
| "picking grapes off their stems" / "pick up a screw on the floor" / "install a light bulb" | grasping | forbes-2026-neo-hands |
| "lift a 20-pound kettlebell" | grasping | forbes-2026-neo-hands |
| "recognize objects in cluttered spaces, and choose the appropriate hand dynamically based on the task" | bimanual | therobotreport-2026-redwood |

All four are demo or marketing descriptions; none reports a trial count or success rate.

### Ability Hand
| Raw task phrase | Category | Source |
|---|---|---|
| "zero-shot transfer of our learned policies to a real-world PSYONIC Ability Hand, with a 90% success rate across objects" (dexterous grasping) | grasping | shi-2025-adaptive-grasp |

### Aero Hand Open
| Raw task phrase | Category | Source |
|---|---|---|
| "opens soda can like humans" (demo video, not a formal evaluation) | grasping | interestingengineering-2026-aero-hand-soda-can (unverified — see `sources.md`) |

### AGILINK OmniHand 3 Ultra-T
| Raw task phrase | Category | Source |
|---|---|---|
| "autonomous in-hand ball rotation demonstrated" | in-hand-reorientation | humanoidsdaily-2026-agilink-ultra-m-contact |

Not counted for this hand: balloon-animal folding and feather handling, which the same
press coverage attributes explicitly to the **sibling Ultra-M** SKU, not the Ultra-T.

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

### Figure 03 Hand
| Raw task phrase | Category | Source |
|---|---|---|
| "laundry, cleaning, and doing dishes, all autonomously" | other | therobotreport-2026-figure03 |
| tactile sensor "sensitive enough to register the weight of a paperclip resting on your finger"; grasping objects "fragile, irregular, or moving" without slipping | grasping | figure-2025-figure03-blog |

No controlled trial, benchmark, or success rate was found for this hand — both rows are
marketing or demo phrasing.

### Franka Hand
No tasks recorded — hardware-only stub, no learning-method or task-evaluation paper
opened in this pass.

### Inspire Robots RH56 series (RH56DFX / RH56BFX)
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

### Linker Hand L20
No task rows recorded — no individual-paper task evaluation found, only generic vendor
marketing language ("precise, delicate manipulation"; education/research and industrial
automation use cases).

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

### Robot Era XHand1
| Raw task phrase | Category | Source |
|---|---|---|
| "use the left hand to hold up the object and the right hand to close the cover" (Notebook task, bimanual, articulated object) | bimanual | dexmachina-2025-arxiv |
| Mixer task (lid-closing on an articulated container, evaluated across all benchmarked hands) | assembly | dexmachina-2025-arxiv |
| "chucking plush toys into a box, cutting a withered leaf from a plant stem, handling robotic gears, pumping a balloon, and shooting plastic marbles" (vendor demonstration on XBot-L, not a quantitative trial) | other | roboticstomorrow-2024-xhand-debut; manufacturingtomorrow-2024-xhand-debut |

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

### SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH)
| Raw task phrase | Category | Source |
|---|---|---|
| "manipulate a tweezer-like tool to grasp objects" (spheres, cubes, cylinders, tetrahedra, and daily objects such as vitamin bottles, tape, binder clips) | tool-use | xu-2025-svh |
| executes 14 of 16 Cutkosky grasps; reliably grasps 20 different household objects | grasping | ruehl-2014-svh |

### Tesla Optimus Gen 3 hand
| Raw task phrase | Category | Source |
|---|---|---|
| "handle objects as delicate as an egg or a glass vial without crushing them" | grasping | optimusk-2026-hardware (unverified aggregator) |
| laundry-folding demonstration ("very good" tactile sensing per Tesla board chair Robyn Denholm) | deformable | optimusk-2026-hardware (unverified aggregator) |
| "over 3,000 discrete manipulation tasks" (marketing claim, no task list given) | other | droids-2026-forearm |

Every row here rests on a `Verified: no` aggregator or on an unenumerated marketing claim.
Retained in the counts for consistency with the vendor-demo convention, but this is the
weakest-evidence row set in the file.

### Tesollo DG-5F-S (20-DoF)
| Raw task phrase | Category | Source |
|---|---|---|
| "In-Hand Box Flipping" | in-hand-reorientation | kim-2026-contact-grounded-policy |
| "Fragile Egg Grasping" | grasping | kim-2026-contact-grounded-policy |
| "Dish Wiping" | tool-use | kim-2026-contact-grounded-policy |

**All three are simulation-only.** The paper's real-hardware experiments used an Allegro
V5, not the DG-5F. These are the only new rows in this expansion backed by an individual
paper, and none of them ran on the physical hand.

### Unitree Dex5-1
No task rows recorded — no research-level task evaluation found tying a specific reported
task or trial to this hand, only vendor demo footage (card-playing, orange-picking) with
no reported protocol.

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

Version caution: these papers say "Allegro Hand" without a generation. See the third
headline finding in `hardware-comparison.md`.

### Wonik Allegro Hand V5
No task rows recorded. Wonik's own material shows "bottle opening and cabinet door
manipulation" demos for the **V5 Sense** SKU, which this row does not cover, and which is
vendor footage rather than a reported trial.

### Wuji Hand 2
No task rows counted. A vendor GitHub repository title asserts "in-hand reorientation RL
with sim-to-real deployment," but the repository was never fetched, the source is
`Verified: no`, and a repo title is not a reported task. Recorded here as a lead, excluded
from the matrix — unlike the Aero Hand and Tesla rows, where an actual demonstration was
described by a third party.
