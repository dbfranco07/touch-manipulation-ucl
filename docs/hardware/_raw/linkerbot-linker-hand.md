---
hand_name: Linker Hand L20
manufacturer: LinkerBot / 灵心巧手 (Beijing Linker Technology)
year_introduced: unclear
hand_class: underactuated
availability: research-product
n_dof: 21
n_doa: 16
n_fingers: 5
actuation: other
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: 20
payload_kg: 10
mass_g: 1100
repeatability_mm: 0.2
control_freq_hz: unclear
comms: CAN/RS-485
tactile_present: yes
tactile_type: resistive
tactile_coverage: unclear
tactile_taxels: unclear
price_usd: 9999
price_year: 2026
open_cad_bom: no
sim_model_mjcf: no
sim_model_urdf: yes
menagerie_dir: none
primary_citation: linkerbot-2026-l20-openelab
spec_source_keys: linkerbot-2026-l20-openelab;linkerbot-2026-l20-extendrobotics;linkerbot-2026-l20-aifitlab;linkerbot-2025-pandaily-profile;robotsusa-2026-linkerbot-catalog;linker-bot-2026-github-org;linker-bot-2026-github-urdf;linker-bot-2026-github-sim;playrobot-2026-l20-shop;zhihu-2026-linkerbot-tactile;zhihu-2026-linkerbot-funding;robotshop-2026-l20-title
notes: |
  SKU locked to the Linker Hand L20 (the 16-active/21-joint "Pro" model), the flagship
  DoF/tactile SKU that resellers most consistently spec-sheet. LinkerBot is a product
  family, not one hand: the same GitHub (linkerhand-urdf) and reseller catalogs (RobotsUSA)
  also list L6 (11 joints, ~623.5 g), O6 (11 joints, ~370 g), L10, "L20 Lite" (20 joints,
  800 g, piezoresistive standard), L25/L30 (25 joints = 22 active + 3 passive, tendon-driven,
  CAN FD, 1.4 kg), O7, and T12. Naming is inconsistent across sources: the same
  25-joint/22-active tendon-driven SKU is called "L25" in some listings (e.g. RoboHub/X,
  ROS2 SDK repo names) and "L30" in others (pandaily profile, RobotsUSA catalog,
  linker-sim repo) — treated as the same SKU under two names, not merged into the L20 row.
  Company (LinkerBot, founded 2023 per pandaily) claims >10,000 units delivered in 2025 and
  quotes an "80% global market share in high-DOF dexterous hands" (self-reported, no
  independent audit found). No CNY list price for the L20 itself was found with a stated
  date/rate basis, so no CNY->USD conversion was attempted; a search-summary-only source
  reported a "L20 Pro"/"T20 titanium" variant at ~49,999 CNY, which is a different SKU
  variant and is not used for any field value (see Conflicts).
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Linker Hand L20 | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab |
| manufacturer | LinkerBot / 灵心巧手 (Beijing) | linkerbot-2025-pandaily-profile |
| year_introduced | unclear (company founded 2023; L20 was already revenue-generating in 2024 per a funding-round writeup, but no source states an explicit release/introduction year for the L20 SKU itself) | linkerbot-2025-pandaily-profile; zhihu-2026-linkerbot-funding |
| hand_class | underactuated (21 joints, "16 active + 5 passive") | linkerbot-2026-l20-openelab; linkerbot-2026-l20-extendrobotics; linkerbot-2026-l20-aifitlab |
| n_dof | 21 (joints before coupling: 16 active + 5 passive) | linkerbot-2026-l20-openelab; linkerbot-2026-l20-extendrobotics; linkerbot-2026-l20-aifitlab |
| n_doa | 16 (independently driven/active joints) | linkerbot-2026-l20-openelab; linkerbot-2026-l20-extendrobotics; linkerbot-2026-l20-aifitlab |
| n_fingers | 5 (marketed as "五指靈巧手" / five-finger dexterous hand) | playrobot-2026-l20-shop |
| actuation | other (vendor language: "linkage-drive transmission with proprietary/self-developed motor modules" — not explicitly labeled servo, BLDC, or tendon; tendon drive is the separate L25/L30 SKU) | linkerbot-2026-l20-openelab; linkerbot-2026-l20-extendrobotics; linkerbot-2026-l20-aifitlab |
| fingertip_force_n | 20 (four fingers, max); thumb stated separately at 18 N; a 100 N combined five-finger grasp figure also appears | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab; robotsusa-2026-linkerbot-catalog |
| payload_kg | 10 | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab |
| mass_g | 1100 | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab |
| repeatability_mm | 0.2 (±0.2 mm) | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab |
| comms | CAN / RS-485 (selectable interface) | linkerbot-2026-l20-openelab; linkerbot-2026-l20-aifitlab |
| tactile_present | yes | linkerbot-2026-l20-openelab; linker-bot-2026-github-org |
| tactile_type | resistive ("pressure-resistive sensing as standard," with optional capacitive or vision-tactile add-on paths) | linkerbot-2026-l20-openelab |
| price_usd | 9999 (this reseller's list price for the L20; conflicts with two other resellers — see Conflicts) | linkerbot-2026-l20-aifitlab |
| price_year | 2026 (page accessed 2026; no explicit "as of" date on the page itself) | linkerbot-2026-l20-aifitlab |
| open_cad_bom | no (only URDF/mesh files found publicly; no BOM or manufacturing drawings) | linker-bot-2026-github-urdf |
| sim_model_urdf | yes (public `linkerhand-urdf` repo lists an `L20` model directory) | linker-bot-2026-github-urdf |
| sim_model_mjcf | no, for this specific SKU (the `linker-sim` repo generates MJCF for Linkerhand L6/O6/L25/L30 per its own description, but does not list L20 among the hands it composes) | linker-bot-2026-github-sim |
| menagerie_dir | none (checked locally against `mujoco_menagerie/`; no directory exists) | — (local repo check) |
| notes | see frontmatter | — |

## Sources
- `linkerbot-2026-l20-openelab` — OpenELab, "LINKERBOT Linker Hand L20 21-DOF Dexterous Robotic" product page. Type: product-page. URL: https://openelab.io/products/linker-hand-linkerbot-l20-21. Verified: yes (fetched successfully).
- `linkerbot-2026-l20-extendrobotics` — Extend Robotics, "Linkerbot Linker Hand L20" product page. Type: product-page. URL: https://www.extendrobotics.com/product-page/linkerbot-linker-hand-l20. Verified: no (WebFetch returned HTTP 404 on this pass; spec figures attributed to it come from a WebSearch summary of the same page indexed elsewhere, not a direct successful fetch in this session — treated as corroborating only, not sole support).
- `linkerbot-2026-l20-aifitlab` — AIFITLAB, "LINKERBOT Linker Hand L20" product page. Type: product-page. URL: https://aifitlab.com/products/linkerbot-linker-hand-l20. Verified: yes (fetched successfully).
- `linkerbot-2025-pandaily-profile` — Pandaily, "The Hand That Could Change Everything: Inside Linkerbot's Quest to Build the World's Most Dexterous Robotic Hand." Type: individual-paper (trade press company profile). URL: https://pro.pandaily.com/p/the-hand-that-could-change-everythinginside. Verified: yes (fetched successfully).
- `robotsusa-2026-linkerbot-catalog` — RobotsUSA, "Linkerbot Dexterous Robotic Hands & Manipulation" catalog page. Type: product-page. URL: https://www.robotsusa.com/Linkerbot.htm. Verified: yes (fetched successfully).
- `linker-bot-2026-github-org` — GitHub, `linker-bot` organization page (repo listing). Type: datasheet (primary-source repo index). URL: https://github.com/linker-bot. Verified: yes (fetched successfully).
- `linker-bot-2026-github-urdf` — GitHub, `linker-bot/linkerhand-urdf` repository, "LinkerHand Dexterous Hands URDF Model Files Repository." Type: datasheet. URL: https://github.com/linker-bot/linkerhand-urdf. Verified: yes (fetched successfully).
- `linker-bot-2026-github-sim` — GitHub, `linker-bot/linker-sim` repository, "Bimanual RL simulation workspace for AR5/P7/A7-lite arms paired with Linkerhand L6/O6/L25/L30, with Isaac Sim, MuJoCo, and Viser backends." Type: datasheet. URL: https://github.com/linker-bot/linker-sim. Verified: yes (fetched successfully).
- `playrobot-2026-l20-shop` — PlayRobot, "Linker Hand L20 五指靈巧手" shop listing. Type: product-page. URL: https://shop.playrobot.com/products/linker-hand-l20. Verified: yes (fetched successfully, though page had limited spec detail).
- `zhihu-2026-linkerbot-tactile` — Zhihu, article describing LinkerHand tactile/force/vision multi-modal sensing stack. Type: survey (secondary Chinese-language write-up). URL: https://zhuanlan.zhihu.com/p/1965095212423573658. Verified: no (WebSearch snippet only, not directly fetched). Not used as sole support for any numeric field.
- `zhihu-2026-linkerbot-funding` — Zhihu, "灵心巧手完成数亿元A轮融资" (LinkerBot completes a several-hundred-million-yuan Series A). Type: survey (secondary). URL: https://zhuanlan.zhihu.com/p/1965095212423573658. Verified: no (WebSearch snippet only). Used only for the qualitative funding/revenue context in `notes`, not for any numeric spec cell.
- `robotshop-2026-l20-title` — RobotShop / RobotShop UK, "Linker Hand L20" listing titles ("20-DOF Multi-Sensor Dexterous Hand with EtherCAT/CAN & ROS 2 Support"). Type: product-page. URL: https://www.robotshop.com/products/robx-linker-hand-l20 (and UK mirror). Verified: no (WebFetch returned HTTP 403 on both the main and UK pages and on the linked PDF manual; only search-result titles were visible). Not used as sole support for any field; recorded only to flag the "20-DOF" and "EtherCAT" conflicts below.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No arXiv paper or individual-paper evidence was found in this pass of a specific learning method (RL, imitation, VLA, or analytic control) being run on a Linker Hand SKU. Searches for "Linker Hand"/"LinkerHand" combined with RL, teleoperation, and dataset keywords returned only unrelated hand-manipulation papers (e.g. Shadow Hand, generic multi-fingered-hand RL work). The `linker-sim` GitHub repo is described as an "RL simulation workspace" for Linkerhand models, which implies in-house RL tooling exists, but this is a code repository, not a published paper reporting results — not counted as method evidence. | linker-bot-2026-github-sim | none (repo description only, not a policy-evaluation paper) |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| unclear — no individual-paper task evaluation found; only generic vendor marketing language such as "precise, delicate manipulation" and "教育科研、工业自动化" (education/research, industrial automation) use cases | — | — |

## Conflicts noted
- **DoF/DoA convention**: this stub records n_dof=21 / n_doa=16 (joints before coupling vs. independently actuated joints), per `linkerbot-2026-l20-openelab` and `linkerbot-2026-l20-aifitlab`, which both explicitly state "21 joints (16 active + 5 passive)." RobotShop's product titles (`robotshop-2026-l20-title`, unverified — 403 on direct fetch) instead market the same hand as "20-DOF," which appears to be a rounded/marketing figure rather than either the joint count or the actuator count — not resolved, flagged only.
- **Price**: three different reseller list prices were found for the L20, none stated as authoritative vendor MSRP: $9,999 (`linkerbot-2026-l20-aifitlab`, used as the recorded value), $12,183.92 (`robotsusa-2026-linkerbot-catalog`, labeled "L20 (Pro)"), and €13,077.90 ≈ roughly $14,000 (`linkerbot-2026-l20-extendrobotics`, unverified direct fetch). A separate, unverified search-summary source (`zhihu-2026-linkerbot-tactile`/related Chinese coverage) reported a "L20 Pro"/"T20 titanium" variant priced around ¥49,999–¥49,900 (no stated exchange-rate basis or exact date beyond "2025"; not converted or used for `price_usd` per the never-estimate rule). These may reflect different SKU variants (standard vs. "Pro" vs. "titanium/T20") rather than a single disputed number — not resolved.
- **Comms protocol**: `linkerbot-2026-l20-openelab` and `linkerbot-2026-l20-aifitlab` (both direct-fetch, verified) state "CAN/RS-485" only. `robotshop-2026-l20-title` (unverified, title-only) additionally advertises "EtherCAT ... & ROS 2 Support" for what is described as the same L20 product. EtherCAT is not corroborated by any verified source in this pass — flagged, not added to `comms`.
- **Model naming — L25 vs. L30**: the 25-joint (22 active + 3 passive), tendon-driven, CAN-FD SKU is called "L30" by `linkerbot-2025-pandaily-profile` and `robotsusa-2026-linkerbot-catalog`, and by the `linker-bot-2026-github-sim` repo description, but is called "L25" by other indexed listings (an X/RoboHub post, and ROS2-SDK-style repo names such as `linkerhand-l30-sdk` existing alongside general "L25" references in search results). Treated here as the same physical SKU under two names; not merged into this L20 stub per the task's no-blending instruction.
- **Tactile taxel count / coverage**: multiple WebSearch summaries (not a directly verified fetch of any single page) reported a "6×12 tactile array, 72 cells, 200 FPS" figure for the L20, with fingertip (and optionally palm e-skin) coverage. The one directly verified fetch of a dedicated L20 spec page (`linkerbot-2026-l20-openelab`) explicitly stated tactile taxel count was "not specified in the provided documentation." Per the sourcing rule that a WebSearch-snippet-only source cannot solely support a numeric cell, `tactile_taxels` and `tactile_coverage` are recorded as `unclear` rather than 72 / fingertip+phalanx, despite the repeated (but unverified) 72-cell figure — flagged here so it is not lost.
- **Joint torque / force-torque sensing**: several unverified search summaries describe the L20 as including "6-axis force/torque sensing" as part of its multi-sensor stack, but no directly verified fetch confirmed whether this is a per-joint torque sensor (as the `joint_torque_sensing` field asks) versus a single wrist/base F/T sensor. Recorded as `unclear` rather than `yes`, per the no-inference rule.
- **Control frequency**: `linkerbot-2026-l20-aifitlab` (verified fetch) reported "600 kHz communication rate," which reads as a CAN-bus baud rate rather than a control/command loop frequency in Hz as the schema field asks. Not used for `control_freq_hz`; recorded as `unclear` and flagged here rather than silently reinterpreted.
