---
hand_name: Aero Hand Open
manufacturer: TetherIA
year_introduced: 2025
hand_class: tendon-driven
n_dof: 16
n_doa: 7
n_fingers: 5
actuation: tendon-remote
backdrivable: yes
joint_torque_sensing: unclear
fingertip_force_n: 10
payload_kg: unclear
mass_g: 389
repeatability_mm: unclear
control_freq_hz: unclear
comms: USB 2.0
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: 0
price_usd: 314
price_year: 2025
open_cad_bom: yes
sim_model_mjcf: TBD-local
sim_model_urdf: yes
menagerie_dir: TBD-local
primary_citation: tetheria-2025-docs-intro
spec_source_keys: tetheria-2025-docs-intro;tetheria-2026-shop-aero-hand-open;cryptobriefing-2026-tetheria-aero-hand;tetheria-github-aero-hand-open
notes: TetherIA is the manufacturer/originating team (not "Tetheria" — the mujoco_menagerie directory name is tetheria_aero_hand_open, but the org and product are branded TetherIA / Aero Hand Open). Two different prices found for what is likely two different SKUs (kit vs. assembled) — see Conflicts. Design files (CAD/BOM) are open but under CC BY-NC-SA 4.0 (non-commercial); software is Apache-2.0.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Aero Hand Open | tetheria-2025-docs-intro |
| manufacturer | TetherIA | tetheria-2025-docs-intro; tetheria-2026-shop-aero-hand-open |
| year_introduced | 2025 (introduced 2025-09-10 per press coverage) | cryptobriefing-2026-tetheria-aero-hand |
| hand_class | tendon-driven | tetheria-2025-docs-intro |
| n_dof | 16 (16 joints: 7 active, 9 passive) | tetheria-2025-docs-intro |
| n_doa | 7 (7 motors / 7 active DoF) | tetheria-2025-docs-intro; tetheria-2026-shop-aero-hand-open |
| n_fingers | 5 | tetheria-2025-docs-intro |
| actuation | tendon-remote (cable-driven, "7 coreless serial bus servos, cable-driven") | tetheria-2026-shop-aero-hand-open |
| backdrivable | yes ("cable-driven and backdriveable") | tetheria-2026-shop-aero-hand-open |
| fingertip_force_n | ~10 N ("Approximately 10 N") | tetheria-2026-shop-aero-hand-open |
| mass_g | 389 | cryptobriefing-2026-tetheria-aero-hand (consistent with "<400 g" on docs/shop pages) |
| comms | USB 2.0 (also: 6 V DC power input) | tetheria-2025-docs-intro; tetheria-2026-shop-aero-hand-open |
| tactile_present | no (standard build has no tactile sensing; add-ons possible but not a documented standard SKU) | search summary of tetheria docs/GitHub |
| price_usd | 314 (kit/base price reported by press) — see Conflicts for the $720 assembled-unit price | cryptobriefing-2026-tetheria-aero-hand |
| price_year | 2025 | cryptobriefing-2026-tetheria-aero-hand |
| open_cad_bom | yes (STEP files, print-ready files, and BOM.csv all in the GitHub repo `hardware/CAD` and BOM link) | tetheria-github-aero-hand-open |
| sim_model_urdf | yes (mujoco_menagerie's tetheria_aero_hand_open README states the MJCF was derived by loading a source URDF via `mjcf.from_path`, implying a URDF exists upstream) | local repo: mujoco_menagerie/tetheria_aero_hand_open/README.md (not independently found on the public TetherIA GitHub page during this pass) |

## Sources
- `tetheria-2025-docs-intro` — TetherIA, "Aero Hand Open" documentation, intro page. Type: datasheet. URL: https://docs.tetheria.ai/docs/intro/. Verified: yes.
- `tetheria-2026-shop-aero-hand-open` — TetherIA, "Aero Hand Open - Assembled" shop/product page. Type: product-page. URL: https://shop.tetheria.ai/products/aero-hand-open. Verified: yes.
- `cryptobriefing-2026-tetheria-aero-hand` — Crypto Briefing, "TetherIA launches $314 open-source Aero Hand Open for AI research." Type: individual-paper (press coverage, treated as secondary). URL: https://cryptobriefing.com/tetheria-aero-hand-open-source-robotics/. Verified: yes.
- `tetheria-github-aero-hand-open` — TetherIA, `aero-hand-open` GitHub repository (hardware CAD, BOM, firmware). Type: datasheet. URL: https://github.com/TetherIA/aero-hand-open. Verified: yes.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual-paper or survey use of Aero Hand Open in a learning-method study was found in this pass; the hand is marketed toward RL/embodied-AI research (per docs "Sim and RL" page title) but no specific paper reporting results was located. | — | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "opens soda can like humans" (demo video, not a formal evaluation) | grasping | interestingengineering-2026-aero-hand-soda-can (URL found in search: https://interestingengineering.com/innovation/video-robotic-hand-opens-soda-can — not independently WebFetched/verified in this pass) |

## Conflicts noted
- **Price**: $314 reported by Crypto Briefing (framed as the entry/base price) vs. $720.00 listed on TetherIA's own shop page for the "Assembled" SKU. These likely correspond to a DIY-kit price vs. a fully-assembled price rather than a true conflict, but the base source material does not make this explicit, so both are recorded: `price_usd: 314` (`cryptobriefing-2026-tetheria-aero-hand`, 2025) vs. $720 (`tetheria-2026-shop-aero-hand-open`, no explicit year stated on the shop page, treated as current-year 2026 listing).
- **Mass**: 389 g (Crypto Briefing) is consistent with, but more precise than, the "<400 g" rounded figure on TetherIA's own docs and shop pages — not treated as a true conflict.
