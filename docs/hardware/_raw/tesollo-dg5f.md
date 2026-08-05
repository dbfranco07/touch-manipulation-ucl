---
hand_name: Tesollo DG-5F-S (20-DoF)
manufacturer: Tesollo Inc. (South Korea)
year_introduced: 2026
hand_class: fully-actuated-rigid
availability: research-product
n_dof: 20
n_doa: 20
n_fingers: 5
actuation: other
backdrivable: yes
joint_torque_sensing: unclear
fingertip_force_n: 19.4
payload_kg: 7
mass_g: 880
repeatability_mm: unclear
control_freq_hz: 500
comms: EtherNet (TCP/IP); Modbus (RTU, TCP)
tactile_present: optional
tactile_type: unclear
tactile_coverage: fingertip
tactile_taxels: unclear
price_usd: 7645
price_year: 2026
open_cad_bom: partial
sim_model_mjcf: yes
sim_model_urdf: yes
menagerie_dir: none
primary_citation: tesollo-2026-dg5fs-product-page
spec_source_keys: tesollo-2026-dg5fs-product-page;tesollo-2026-dg5f-product-page;tesollo-2026-dg5fm-product-page;tesollo-2026-dg5f-news-uid125;knoxlabs-2026-dg5fs-product-page;therobotreport-2026-dg5fs-actuator;geeky-gadgets-2026-dg5fs;interestingengineering-2026-dg5fs;tesollo-github-2026-tesollo-model
notes: |
  Tesollo sells at least three distinct SKUs under the "DG-5F" family, and press coverage
  frequently blurs which one a given number describes:
  (1) DG-5F (base/original, unveiled RoboWorld 2024 / CES 2025) — 20 DoF, ~1.4 kg, ~7 kg
      max grip, Direct Drive, Modbus RTU/TCP. Per en.tesollo.com/dg-5f/ and the Tesollo
      news release (uid=125).
  (2) DG-5F-S (compact variant, launched ~Jan-Mar 2026) — 20 DoF (or 15-DoF sub-variant),
      880 g (20-DoF) / 780 g (15-DoF), 500 Hz control, EtherNet(TCP/IP)+Modbus(TCP),
      priced $7,645 (20-DoF) / $6,545 (15-DoF) per Knoxlabs (US reseller). THIS is the SKU
      chosen for this stub's identifying fields because it is the only variant with a
      public, itemized USD price and a full public URDF/MJCF asset set.
  (3) DG-5F-M (larger variant) — 20 DoF, 1,763 g, 250 Hz control, higher payload
      (2.5/5 kg pinching, 10/20 kg enveloping), Modbus(RTU,TCP)+EtherNet(TCP/IP), ROS2.
  Actuation is described everywhere as "Direct Drive DC Motors (no gearbox)" but no
  source states brushless vs. brushed explicitly, so `actuation` is recorded as `other`
  rather than mapped to the schema's `BLDC-direct` value — that would be an inference.
  `backdrivable: yes` rests on secondary tech-press wording ("backdrivable joints") from
  Geeky Gadgets and Interesting Engineering, not on a WebFetch of the official Tesollo
  spec table itself, which did not surface the word "backdrivable" in this pass — flagged,
  not silently upgraded to a stronger source.
  `joint_torque_sensing` is `unclear`: only fingertip-level force/torque add-on sensors
  (4-axis F/T on DG-5F-S; 6-axis F/T / 3-axis force / tactile as separate optional SKUs on
  DG-5F-M) are documented — no source states a per-joint torque sensor.
  Tesollo (the company) is a registered EtherCAT Technology Group vendor and states general
  expertise in EtherCAT/CAN/CAN-FD/RS-485 circuit design, but no source ties CAN or EtherCAT
  specifically to the DG-5F/DG-5F-S product itself — only Modbus and EtherNet(TCP/IP) are
  documented on the product pages, so `comms` records only what is attested for this
  product, not the company's broader protocol portfolio.
  Repeatability is published only as an angular figure (±0.1° per joint, Knoxlabs), not in
  mm as the schema field requires, and no source gives finger-length/kinematics needed to
  convert it — recorded as `unclear` rather than converting.
  `payload_kg` uses the enveloping-grip rated value (7 kg); pinching-grip rated payload is
  1 kg for the same SKU — a large spread depending on grip mode, noted rather than averaged.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Tesollo DG-5F-S, 20-DoF configuration | tesollo-2026-dg5fs-product-page; knoxlabs-2026-dg5fs-product-page |
| manufacturer | Tesollo Inc., South Korea | tesollo-2026-dg5fs-product-page |
| year_introduced | 2026 (DG-5F-S launch coverage dated Jan 28 2026 / Mar 13 2026; base DG-5F shown RoboWorld 2024/CES 2025) | knoxlabs-2026-dg5fs-product-page; therobotreport-2026-dg5fs-actuator |
| hand_class | fully-actuated-rigid (20 independently driven joints, direct drive, no underactuation stated) | tesollo-2026-dg5fs-product-page |
| n_dof | 20 (4 DoF x 5 fingers) | tesollo-2026-dg5fs-product-page |
| n_doa | 20 ("4 independently driven joints" per finger x 5) | therobotreport-2026-dg5fs-actuator |
| n_fingers | 5 | tesollo-2026-dg5fs-product-page |
| actuation | Direct Drive DC motor, no gearbox; brushless/brushed not stated — recorded as `other` | tesollo-2026-dg5fs-product-page; therobotreport-2026-dg5fs-actuator |
| backdrivable | yes ("Backdrivable Joints"; "features backdrivable joints") | geeky-gadgets-2026-dg5fs; interestingengineering-2026-dg5fs |
| joint_torque_sensing | unclear (only optional fingertip F/T add-on sensors documented, no per-joint torque sensor stated) | tesollo-2026-dg5fs-product-page; tesollo-2026-dg5fm-product-page |
| fingertip_force_n | 19.4 (max, per finger, 20-DoF variant) | knoxlabs-2026-dg5fs-product-page |
| payload_kg | 7 (enveloping, rated; max 12. Pinching rated 1 / max 2 — see notes) | knoxlabs-2026-dg5fs-product-page; tesollo-2026-dg5fs-product-page |
| mass_g | 880 (20-DoF variant; 780 g for 15-DoF sub-variant) | tesollo-2026-dg5fs-product-page; knoxlabs-2026-dg5fs-product-page; geeky-gadgets-2026-dg5fs; interestingengineering-2026-dg5fs |
| repeatability_mm | unclear (published only as ±0.1° per joint, not convertible to mm without kinematic data) | knoxlabs-2026-dg5fs-product-page |
| control_freq_hz | 500 | tesollo-2026-dg5fs-product-page; geeky-gadgets-2026-dg5fs |
| comms | EtherNet (TCP/IP); Modbus (RTU, TCP) | tesollo-2026-dg5fs-product-page; tesollo-2026-dg5f-news-uid125 |
| tactile_present | optional (optional fingertip tactile sensor; optional 4-axis F/T sensor scheduled to ship) | tesollo-2026-dg5fs-product-page |
| tactile_type | unclear (sensing modality — resistive/capacitive/barometric/etc — not stated) | tesollo-2026-dg5fs-product-page |
| tactile_coverage | fingertip | tesollo-2026-dg5fs-product-page |
| tactile_taxels | unclear | — |
| price_usd | 7645 (20-DoF variant; 6545 for 15-DoF variant) | knoxlabs-2026-dg5fs-product-page |
| price_year | 2026 | knoxlabs-2026-dg5fs-product-page |
| open_cad_bom | partial (public URDF, MJCF, STL/DAE meshes, USD; no BOM or manufacturing drawings found) | tesollo-github-2026-tesollo-model |
| sim_model_mjcf | yes (`dg5fs_left.xml`, `dg5fs_right.xml`, 15-DoF variants, in `tesollo_model/dg5fs/`) | tesollo-github-2026-tesollo-model |
| sim_model_urdf | yes (`dg5fs_left.urdf`, `dg5fs_right.urdf`, 15-DoF and mount variants) | tesollo-github-2026-tesollo-model |
| menagerie_dir | none (checked locally; no directory in this repo) | — |
| notes | see frontmatter | — |

## Sources
- `tesollo-2026-dg5fs-product-page` — Tesollo Inc., "DG-5F-S | Compact & Lightweight High-DoF Robotic Hand" product page. Type: product-page. URL: https://en.tesollo.com/dg-5f-s/. Verified: yes (fetched successfully).
- `tesollo-2026-dg5f-product-page` — Tesollo Inc., "DG-5F | Humanoid Robotic Hand for Dexterous Manipulation" product page. Type: product-page. URL: https://en.tesollo.com/dg-5f/. Verified: yes (fetched, but content returned largely overlapped with DG-5F-M page on first pass — treated as lower-confidence for DG-5F-specific numbers; base-model mass/payload instead corroborated via the news release below).
- `tesollo-2026-dg5fm-product-page` — Tesollo Inc., "DG-5F-M | Humanoid Robotic Hand for Dexterous Manipulation" product page. Type: product-page. URL: https://en.tesollo.com/dg-5f-m/. Verified: yes (fetched successfully). Used only for the DG-5F-M variant comparison in notes, not for DG-5F-S identifying fields.
- `tesollo-2026-dg5f-news-uid125` — Tesollo Inc., "TESOLLO Unveils High-Performance Humanoid Robot Hand, DG-5F," news release. Type: product-page (vendor press release). URL: https://en.tesollo.com/news/?mod=document&uid=125. Verified: yes (fetched successfully).
- `knoxlabs-2026-dg5fs-product-page` — Knoxlabs, "DG-5F-S Robotic Hand" product/reseller page. Type: product-page (authorized US reseller listing; itemized price and detailed spec table). URL: https://www.knoxlabs.com/products/dg-5f-s-robotic-hand. Verified: yes (fetched successfully).
- `therobotreport-2026-dg5fs-actuator` — The Robot Report, "TESOLLO uses own actuator in DG-5F-S humanoid robotic hand." Type: individual-paper (trade press, treated as secondary/product-adjacent). URL: https://www.therobotreport.com/tesollo-uses-own-actuator-dg-5f-s-humanoid-robotic-hand/. Verified: yes (fetched successfully).
- `geeky-gadgets-2026-dg5fs` — Geeky Gadgets, "Tesollo DG-5F-S Humanoid Robotic Hands: 20 DoF, Backdrivable Joints & 12kg Grip." Type: individual-paper (tech press). URL: https://www.geeky-gadgets.com/tesollo-dg-5f-s-robotic-hand/. Verified: yes (fetched successfully).
- `interestingengineering-2026-dg5fs` — Interesting Engineering, "South Korean firm unveils robotic hand with human-scale dexterity at under 2 lb." Type: individual-paper (tech press). URL: https://interestingengineering.com/ai-robotics/south-korean-robotic-hand. Verified: yes (fetched successfully).
- `tesollo-github-2026-tesollo-model` — Tesollo, `tesollodelto/tesollo_model` GitHub repository, `dg5fs/` directory (URDF, MJCF, mesh, and USD assets). Type: datasheet (source assets, not prose spec sheet). URL: https://github.com/tesollodelto/tesollo_model/tree/main/dg5fs. Verified: yes (directory listing fetched successfully; individual file contents not opened).
- `kim-2026-contact-grounded-policy` — "Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding" (arXiv, posted ~2026-03). Type: individual-paper. URL: https://arxiv.org/abs/2603.05687 (HTML: https://arxiv.org/html/2603.05687). Verified: yes (fetched successfully). Used only in Learning methods / Tasks sections below, not for hardware spec fields — this paper uses a *simulated* DG-5F, not physical hardware.
- `chun-2025-isyhand` — "ISyHand: A Dexterous Multi-finger Robot Hand with an Articulated Palm" (arXiv). Type: individual-paper. URL: https://arxiv.org/html/2509.26236v1. Verified: yes (fetched). Cites the Tesollo DG-5F only as a reference to a concurrent hand design in its conclusion — no experiments run on Tesollo hardware; not used for any spec value, listed here only to document a search dead-end.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| imitation-teleop | "Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact Grounding" — trains a diffusion-based visuotactile policy from VR-teleoperated demonstrations (Meta Quest 3 in sim, OptiTrack + instrumented glove on real hardware); evaluated in simulation on a "Tesollo DG-5F five-finger 20-DoF hand" paired with a UR5 arm. Real-hardware experiments in this paper used an Allegro V5 hand, not the DG-5F — the DG-5F results are simulation-only. | kim-2026-contact-grounded-policy | Tesollo DG-5F used only as the simulated embodiment; no physical DG-5F hardware run reported. |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "In-Hand Box Flipping" | in-hand-reorientation | kim-2026-contact-grounded-policy |
| "Fragile Egg Grasping" | grasping | kim-2026-contact-grounded-policy |
| "Dish Wiping" | tool-use | kim-2026-contact-grounded-policy |

## Conflicts noted
- **Which "DG-5F" a number describes**: Tesollo markets at least three SKUs (DG-5F, DG-5F-S, DG-5F-M) with different mass, payload, and control-frequency specs, and generic web/press summaries frequently drop the suffix. Base DG-5F: ~1.4 kg, ~7 kg max grip, Modbus RTU/TCP only, no stated control frequency (`tesollo-2026-dg5f-news-uid125`). DG-5F-S: 880 g, 500 Hz, EtherNet+Modbus, $7,645 (`knoxlabs-2026-dg5fs-product-page`). DG-5F-M: 1,763 g, 250 Hz, higher payload, ROS2-emphasized (`tesollo-2026-dg5fm-product-page`). This stub deliberately scopes all identifying fields to DG-5F-S; numbers for the other two are kept in `notes` only, not merged into the main fields.
- **Actuation type wording**: all sources call it "Direct Drive" but never state brushless vs. brushed motor construction; `therobotreport-2026-dg5fs-actuator`'s own headline ("uses own actuator") implies a proprietary in-house motor without naming the motor topology. Recorded as `other` rather than inferring `BLDC-direct`.
- **Backdrivability sourcing**: asserted by two tech-press write-ups (`geeky-gadgets-2026-dg5fs`, `interestingengineering-2026-dg5fs`) but not found verbatim on the vendor's own DG-5F-S spec page (`tesollo-2026-dg5fs-product-page`) in this pass. Recorded as `yes` per rule (source-backed, not memory), but the discrepancy between primary vendor copy and secondary press coverage is flagged rather than silently treated as fully vendor-confirmed.
- **Comms protocol scope**: Tesollo (company-level) states EtherCAT Technology Group membership and general CAN/CAN-FD/EtherCAT/RS-485 circuit-design expertise, but no source ties CAN or EtherCAT specifically to the DG-5F/DG-5F-S product — only Modbus and EtherNet(TCP/IP) are documented at the product level. Recorded `comms` at the product-attested level only; company-wide protocol capability is not the same claim.
- **Repeatability units**: published only as ±0.1° per joint (angular), not mm as the schema field expects; no finger/link-length data available in any source to convert. Field left `unclear` rather than converted or estimated.
- **Payload figures depend heavily on grip mode**: DG-5F-S 20-DoF pinching payload (1 kg rated / 2 kg max) vs. enveloping payload (7 kg rated / 12 kg max) differ by 7x; the single `payload_kg` field uses the enveloping-rated figure (7 kg), consistent with "rated grasp payload" per the column spec, but this is a large spread worth surfacing rather than collapsing silently.
