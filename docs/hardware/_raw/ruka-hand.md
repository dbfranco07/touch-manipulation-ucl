---
hand_name: RUKA
manufacturer: New York University (Pinto Lab / General Robotics Lab)
year_introduced: 2025
hand_class: tendon-driven
n_dof: 15
n_doa: 11
n_fingers: 5
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: 4.2 (max, per aimodels.fyi summary of paper); 2.74 (pinch force, per same source) — see Conflicts noted
payload_kg: 6 (power grasp, per aimodels.fyi); 6.03 also reported (alphaxiv summary); 1.5 (shopping-bag lift demo, alphaxiv summary) — see Conflicts noted
mass_g: unclear
repeatability_mm: unclear
control_freq_hz: 40 (direct control, per alphaxiv summary of paper); 25 (learned controller, per alphaxiv summary); 15 (fingertip-tracking data collection, per humanoidsdaily/aggregated web summary) — see Conflicts noted
comms: USB (per github.com/ruka-hand/RUKA README summary)
tactile_present: no
tactile_type: none
tactile_coverage: none
tactile_taxels: unclear
price_usd: 1300
price_year: 2025
open_cad_bom: yes — Onshape CAD, assembly instructions, code and data at ruka-hand.github.io and github.com/ruka-hand/RUKA (MIT license)
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: zorin-2025-ruka
spec_source_keys: zorin-2025-ruka, ruka-2025-project-site, ruka-2025-github, liu-2026-rukav2
notes: RUKA is fully open-sourced (MIT license), tendon-driven, underactuated (15 DOF driven by 11 Dynamixel servos located in the forearm, connected via high-tensile braided fishing line). No joint encoders — joint/fingertip control is learned from MANUS-glove motion-capture data (LSTM+MLP mapping) rather than analytically modeled, because tendon stretch and friction make analytic tendon models unreliable. No tactile sensing in the base design. A successor, RUKA-v2 (arXiv 2603.26660, NYU, 2026), adds a 2-DOF parallel wrist and finger abduction/adduction and reports large teleoperation usability gains (51.3% task-completion-time reduction, 21.2% success-rate increase) versus the original RUKA; RUKA-v2's own Table 1 independently corroborates the original RUKA's 15 total DOF / 11 actuated DOF, tendon-driven actuation, ~$1.3K cost, and absence of tactile sensing.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | RUKA | zorin-2025-ruka |
| manufacturer | New York University | zorin-2025-ruka |
| year_introduced | 2025 (arXiv submitted April 17, 2025; RSS 2025 venue) | zorin-2025-ruka |
| hand_class | tendon-driven | zorin-2025-ruka |
| n_dof | 15 underactuated DOF across 5 fingers | zorin-2025-ruka; ruka-2025-project-site |
| n_doa | 11 (Dynamixel servos: 4 for index, 2 each for middle/ring/pinky, 3 for thumb) | zorin-2025-ruka (via alphaxiv summary); liu-2026-rukav2 (Table 1: 15/11) |
| n_fingers | 5 | zorin-2025-ruka; ruka-2025-project-site |
| actuation | tendon-remote (Dynamixel servos in forearm driving tendons via braided fishing line) | zorin-2025-ruka |
| fingertip_force_n | 4.2 N max / 2.74 N pinch | zorin-2025-ruka (via aimodels.fyi summary) |
| payload_kg | 6 kg power grasp / 6.03 kg payload capacity / 1.5 kg demo lift | zorin-2025-ruka (via aimodels.fyi and alphaxiv summaries) |
| control_freq_hz | 40 Hz direct / 25 Hz learned controller / 15 Hz data-collection loop | zorin-2025-ruka (via alphaxiv and humanoidsdaily-aggregated summaries) |
| comms | USB | ruka-2025-github |
| tactile_present | no | zorin-2025-ruka (via alphaxiv summary: "current design lacks tactile sensors"); liu-2026-rukav2 (Table 1: "Not equipped") |
| tactile_type | none | zorin-2025-ruka |
| tactile_coverage | none | zorin-2025-ruka |
| price_usd | under $1,300 | zorin-2025-ruka; ruka-2025-project-site |
| price_year | 2025 | zorin-2025-ruka |
| open_cad_bom | yes, MIT license, Onshape CAD + assembly instructions + code/data | ruka-2025-github; ruka-2025-project-site |
| primary_citation | RUKA: Rethinking the Design of Humanoid Hands with Learning, arXiv:2504.13165, RSS 2025 | zorin-2025-ruka |

## Sources
- `zorin-2025-ruka` — Zorin, Guzey, Yan, Iyer, Kondrich, Bhattasali, Pinto (NYU). "RUKA: Rethinking the Design of Humanoid Hands with Learning." Type: individual-paper. URL: https://arxiv.org/abs/2504.13165. Verified: yes (fetched, returned title/authors/abstract/date).
- `ruka-2025-project-site` — RUKA project website. Type: product-page. URL: https://ruka-hand.github.io/. Verified: yes (fetched, returned hand specs and cost/assembly claims).
- `ruka-2025-github` — RUKA official code repository README. Type: product-page. URL: https://github.com/ruka-hand/RUKA. Verified: yes (fetched, returned README summary: MIT license, USB, MuJoCo assets folder, links to paper/OSF data).
- `ruka-2025-gitbook` — RUKA hardware assembly instructions. Type: product-page. URL: https://ruka.gitbook.io/instructions. Verified: yes (fetched, returned partial content — page appears to be a documentation index with limited spec detail in the fetched excerpt).
- `liu-2026-rukav2` — Liu, Hu, Ojeda Olarte, Chen, Ma, Ji, Pinto, Bhirangi, Guzey (NYU). "Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning." Type: individual-paper (downstream/successor work; independent corroborating source for original RUKA specs via its own comparison Table 1). URL: https://arxiv.org/html/2603.26660v1. Verified: yes (fetched, returned title, authors, abstract, and Table 1 row for original RUKA).
- `alphaxiv-2025-ruka-overview` — AlphaXiv community overview/summary of arXiv:2504.13165. Type: individual-paper (secondary summary, not peer-reviewed; used to source numeric specs — force, payload, control frequency — not found verbatim in the directly-fetched abstract/HTML). URL: https://www.alphaxiv.org/overview/2504.13165v1. Verified: yes (fetched, returned a detailed specs summary), but note this is a third-party AI-generated summary, not the primary paper text itself — treat numeric claims sourced only from here with caution.
- `aimodels-2025-ruka-overview` — aimodels.fyi summary/details page for arXiv:2504.13165. Type: individual-paper (secondary summary). URL: https://www.aimodels.fyi/papers/arxiv/ruka-rethinking-design-humanoid-hands-learning. Verified: no — this specific URL was not independently re-fetched in this session; numeric claims attributed to it came through an aggregated WebSearch result snippet, not a direct WebFetch of the page.
- `dataconomy-2025-ruka` — Dataconomy news article, "RUKA: Print A High-performance Robot Hand For Under $1300." Type: product-page (press coverage). URL: https://dataconomy.com/2025/04/18/ruka-print-a-high-performance-robot-hand-for-under-1300-usd/. Verified: no — WebFetch returned HTTP 403 Forbidden; content not independently confirmed, cited only via WebSearch snippet.
- `humanoidsdaily-2025-ruka` — Humanoids Daily article, "NYU's Open Source RUKA Hand Promises High Dexterity on a Budget." Type: product-page (press coverage). URL: https://www.humanoidsdaily.com/news/nyus-open-source-ruka-hand-promises-high-dexterity-on-a-budget. Verified: no — page was not directly WebFetched in this session, only surfaced in WebSearch result titles/snippets.
- `openreview-2025-ruka-pdf` — OpenReview-hosted PDF of the RUKA paper. Type: individual-paper. URL: https://openreview.net/pdf/ef747dbdb5ff900621cc9faf408b40f5ae6ad69c.pdf. Verified: no — WebFetch returned only an OpenReview bot-verification/login page, not the actual PDF content.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| imitation-teleop | Joint-to-actuator and fingertip-to-actuator mapping learned from MANUS-glove motion-capture data (LSTM+MLP) to control the tendon-driven, encoderless hand; used for teleoperation via MANUS gloves and Oculus headsets | zorin-2025-ruka | individual-paper |
| RL-real / imitation-teleop (unclear which) | Autonomous policy learning demonstrated on cube flipping (80% success) and bread pick-and-drop (60% success) per alphaxiv summary — exact method (RL vs. imitation) not confirmed from directly-fetched paper text | zorin-2025-ruka (via alphaxiv summary) | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "cube flipping" (autonomous policy, 80% success, per secondary summary) | in-hand-reorientation | zorin-2025-ruka (via alphaxiv summary) |
| "bread pick-and-drop" (autonomous policy, 60% success, per secondary summary) | grasping | zorin-2025-ruka (via alphaxiv summary) |
| teleoperated dexterous tasks via MANUS glove / Oculus | grasping | zorin-2025-ruka |
| bimanual and single-arm teleoperation across 13 dexterous tasks (RUKA-v2 successor, not original RUKA) | bimanual | liu-2026-rukav2 |

## Conflicts noted
- **fingertip_force_n**: 4.2 N (max) reported alongside 2.74 N (pinch force) — these may be two distinct measured quantities rather than a true conflict, but both numbers appear as "the" force figure in different secondary summaries of the same paper. Sources: zorin-2025-ruka (via aimodels.fyi and alphaxiv summaries).
- **payload_kg**: "6 kg power grasp" vs. "6.03 kg payload capacity" vs. "1.5 kg shopping bag" demo lift — three different payload figures appear across secondary summaries of the same paper; unclear if these are the same test reported inconsistently or genuinely different tests. Sources: zorin-2025-ruka (via aimodels.fyi and alphaxiv summaries).
- **control_freq_hz**: 40 Hz (direct control) vs. 25 Hz (learned controller) vs. 15 Hz (data-collection / fingertip-tracking loop) — likely three different operating modes rather than a contradiction, but no single authoritative table was directly fetched to confirm which applies during normal operation. Sources: zorin-2025-ruka (via alphaxiv summary and aggregated WebSearch summary referencing humanoidsdaily-2025-ruka).
- **price_usd**: "under $1,300" (original RUKA, per zorin-2025-ruka / ruka-2025-project-site) vs. "under $2,000" figure that appeared in one secondary summary (alphaxiv) — the $2,000 figure may actually belong to RUKA-v2 ($1,500 per liu-2026-rukav2 abstract) and be a summary conflation rather than a true conflict about the original RUKA. Flagged because it could not be fully resolved from directly-fetched primary text. Sources: zorin-2025-ruka / ruka-2025-project-site ($1,300) vs. alphaxiv-2025-ruka-overview ($2,000, unresolved).
- **n_doa description**: One aggregated WebSearch summary described "11 degrees of freedom - 2 per finger and 3 at the thumb" for the original RUKA, apparently conflating actuated DOA (11) with total DOF (15, per the paper and per liu-2026-rukav2's own Table 1). Noted here as a source-quality caveat rather than a genuine numeric conflict, since the primary paper and the independent RUKA-v2 Table 1 agree on 15 DOF / 11 DOA.
