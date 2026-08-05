---
hand_name: ORCA Hand
manufacturer: ETH Zurich Soft Robotics Lab (Christoph, Eberlein, Katsimalis, Roberti, Sympetheros, Vogt, Liconti, Yang, Cangan, Hinchet, Katzschmann); commercialized/distributed via ORCA Dexterity (orcahand.com)
year_introduced: 2025
hand_class: tendon-driven
n_dof: 17
n_doa: 17
n_fingers: 5
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: "no — paper states no dedicated joint torque/proprioceptive sensing; instead uses an auto-calibration procedure that maps motor positions to joint angles"
fingertip_force_n: unclear
payload_kg: "10.5 kg (using all four fingers in a power grasp) and 2 kg (using only the index finger) — see Conflicts noted for how these two numbers relate"
mass_g: 1200
repeatability_mm: unclear
control_freq_hz: unclear
comms: "USB serial to Dynamixel or Feetech servo bus (auto-detected); baudrate 1 Mbps for hardware v2, 3 Mbps for v1; ROS2 used for higher-level experiment integration"
tactile_present: yes
tactile_type: resistive
tactile_coverage: fingertip
tactile_taxels: 5
price_usd: unclear
price_year: unclear
open_cad_bom: yes
sim_model_mjcf: TBD-local
sim_model_urdf: yes (github.com/orcahand/orcahand_description — "contains the description files for the Orcahand model (both URDF and MJCF)", versioned v1/ and v2/ directories)
menagerie_dir: TBD-local
primary_citation: christoph-2025-orca
spec_source_keys: christoph-2025-orca; eth-2025-orcahandsite; liconti-2026-pomdar; github-2025-orcacore; github-2025-orcadescription; robotis-2026-orcahand; robohorizon-2026-orcalineup; robozaps-2026-orcaspecs; roboticscenter-2026-orcahand
notes: "ORCA (arXiv:2504.04259, Christoph et al., IROS 2025) is a 17-DoF (16 finger DoF + 1 wrist DoF, all actuated — n_doa=17) tendon-driven anthropomorphic hand from ETH Zurich's Soft Robotics Lab. Tendons are 0.4 mm braided nylon fishing line; wrist uses a GT2 timing belt. Fingertips carry RP-C7.6-ST thin-film force-sensing-resistor (FSR) sensors under silicone skin, reported as 'binary' tactile feedback in the paper, with a measured minimum reliably-detected force of 0.05 N over repeated cycles (sensor rated minimum trigger ~0.29 N). No dedicated joint torque sensing; the hand instead relies on a self-calibration routine mapping motor position to joint angle ('popping joints' + auto-calibration + tensioning system are called out as the key reliability innovations). Durability: 10,000+ continuous actuation cycles (~20 h) without failure in bench testing, plus a separate 7+ hour / ~2,000-cycle continuous imitation-learning run and a 2.5 h / 2,250-cycle reliability run. Demonstrated across teleoperation (pen writing, jar opening, liquid pouring, drill use, fidget-spinner spin, cube stacking), imitation learning (diffusion-transformer policy, self-resetting pick-and-place), and zero-shot sim-to-real RL (in-hand ball reorientation, A2C policy trained with 4096 parallel simulated hands). The manufacturer/product identity has evolved during this research window: the original 2025 paper and srl.ethz.ch page describe an academic ETH Zurich lab project; by 2026 a 'shop.orcahand.com' storefront and multiple reseller/news pages (ROBOTIS US, RoboHorizon, RoboZaps) describe an apparently commercialized lineup ('orcahand lite' 9-DoF, 'orcahand' 17-DoF, 'orcahand touch' 17-DoF with a much denser tactile array reported at 351 taxels/hand, Hall-effect, 3D force per taxel) — this Touch/351-taxel product was NOT found described in the primary arXiv paper (which only documents the 5-FSR fingertip-only sensing) and could not be independently verified against a first-party technical spec sheet, so it is flagged rather than merged into the top fields above, which describe the paper's (v1/base) hand. shop.orcahand.com itself could not be resolved via WebFetch (DNS failure, tried twice) despite appearing in search results, so no price/spec claims are taken directly from it. www.orcahand.com and getting-started page return only a bare page title to the fetch tool (client-side-rendered SPA) and could not be used as a text source despite resolving successfully."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | ORCA Hand | christoph-2025-orca |
| manufacturer | ETH Zurich Soft Robotics Lab (D-MAVT / IRIS); orcahand.com project/company | christoph-2025-orca; eth-2025-orcahandsite |
| year_introduced | 2025 (arXiv v1 submitted April 2025; accepted IROS 2025) | christoph-2025-orca |
| hand_class | tendon-driven | christoph-2025-orca |
| n_dof | 17 (16 finger + 1 wrist) | christoph-2025-orca; robotis-2026-orcahand |
| n_doa | 17 (16 finger actuators + 1 wrist actuator, all joints independently actuated) | robotis-2026-orcahand; christoph-2025-orca |
| n_fingers | 5 (thumb + 4 fingers, thumb has abduction) | christoph-2025-orca |
| actuation | tendon-remote (0.4 mm braided nylon tendons driven by remote servo bus — Dynamixel or Feetech, per orca_core repo) | christoph-2025-orca; github-2025-orcacore |
| joint_torque_sensing | no dedicated torque sensor; auto-calibration maps motor position to joint angle instead | christoph-2025-orca |
| payload_kg | 10.5 kg (all four fingers power grasp) / 2 kg (index finger only) | christoph-2025-orca (arXiv v2 HTML) |
| mass_g | 1200 g (~1.2 kg) | christoph-2025-orca (arXiv v2 HTML: "approximately 1.2 kg"); robotis-2026-orcahand ("approximately 1.2 kg") |
| comms | USB serial to Dynamixel/Feetech bus, 1 Mbps (v2 hardware) or 3 Mbps (v1 hardware); ROS2 for experiment integration | github-2025-orcacore; christoph-2025-orca |
| tactile_present | yes | christoph-2025-orca |
| tactile_type | resistive (RP-C7.6-ST thin-film force-sensing resistor) | christoph-2025-orca |
| tactile_coverage | fingertip (all five fingertips, under silicone skin) | christoph-2025-orca |
| tactile_taxels | 5 (one FSR per fingertip, base/v1 model) | christoph-2025-orca |
| open_cad_bom | yes — CAD (STL), MJCF/URDF, control software, BOM, assembly instructions released under MIT / CC licenses on GitHub | github-2025-orcacore; github-2025-orcadescription; christoph-2025-orca |
| sim_model_urdf | yes | github-2025-orcadescription |
| primary_citation | Christoph et al., "ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning," arXiv:2504.04259, IROS 2025 | christoph-2025-orca |

## Sources
- `christoph-2025-orca` — Clemens C. Christoph, Maximilian Eberlein, Filippos Katsimalis, Arturo Roberti, Aristotelis Sympetheros, Michel R. Vogt, Davide Liconti, Chenyu Yang, Barnabas Gavin Cangan, Ronan J. Hinchet, Robert K. Katzschmann, "ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning," arXiv:2504.04259 (v1: April 2025, v2: September 2025), accepted IEEE/RSJ IROS 2025. Type: individual-paper. URL: https://arxiv.org/abs/2504.04259 (full text used: https://arxiv.org/html/2504.04259v2). Verified: yes (fetched abstract page and full HTML text, readable content with matching author list and specs).
- `eth-2025-orcahandsite` — "The ORCA Hand: Open-Source Dexterity at Your Fingertips," Soft Robotics Lab, ETH Zurich project page. Type: product-page (academic lab page). URL: https://srl.ethz.ch/orcahand.html. Verified: yes (fetched, returned readable text on DoF, cost, licensing, lab affiliation).
- `liconti-2026-pomdar` — Davide Liconti, Yuning Zhou, Yasunori Toshimitsu, Ronan Hinchet, Robert K. Katzschmann, "A Benchmark of Dexterity for Anthropomorphic Robotic Hands," arXiv:2604.09294 (submitted April 2026). Type: individual-paper (downstream benchmark using ORCA hand; note authors overlap substantially with the ORCA paper's own lab/co-authors, so this is a downstream-use source rather than a fully independent one). URL: https://arxiv.org/abs/2604.09294 (also https://arxiv.org/html/2604.09294). Verified: yes (fetched abstract, confirmed title/authors/date; fetched HTML body, confirmed it benchmarks ORCA hand configurations from 5 to 16/17 DoF). Note: this paper is item 6 of the assigned survey list.
- `github-2025-orcacore` — GitHub repository `orcahand/orca_core`, "Core Python Controller of the ORCA Hand." Type: product-page (open-source code repo). URL: https://github.com/orcahand/orca_core. Verified: yes (fetched, MIT license, Dynamixel/Feetech auto-detect, baudrate info, arXiv paper link confirmed).
- `github-2025-orcadescription` — GitHub repository `orcahand/orcahand_description`, "description files for the Orcahand model (URDF and MJCF)." Type: product-page (open-source code repo). URL: https://github.com/orcahand/orcahand_description. Verified: yes (fetched README, confirmed URDF+MJCF, v1/v2 directories).
- `robotis-2026-orcahand` — ROBOTIS US product listing, "Orcahand." Type: datasheet/product-page (third-party reseller). URL: https://www.robotis.us/orca-hand. Verified: yes (fetched, returned price $4,500 USD, 17 DoF breakdown, actuator torque figures, mass ~1.2 kg).
- `robohorizon-2026-orcalineup` — "ORCA Dexterity Drops 3 Open-Source Robotic Hands, Starting at $1,500," RoboHorizon Robot Magazine, published March 2026. Type: product-page (trade press / news article, not primary or vendor source). URL: https://robohorizon.com/en-us/news/2026/03/orca-dexterity-drops-3-open-source-robotic-hands-starting-at-1500/. Verified: yes, URL resolves and returns readable article text — but flagged low-confidence: it is a secondary news write-up, not a manufacturer datasheet, and its 351-taxel/Touch-variant claim could not be cross-checked against a first-party spec sheet.
- `robozaps-2026-orcaspecs` — "ORCA Hand - Specifications & Deployment Status," RoboZaps. Type: product-page (independent robotics database/aggregator, not vendor or reseller). URL: https://robozaps.com/products/orca-hand. Verified: yes, URL resolves and returns content — but flagged low-confidence: aggregator-style site with pricing/spec details (e.g. "351 taxels," "ORCA Dexterity, Inc., Delaware corporation") that could not be corroborated against an official source; treated as corroborating-only, not authoritative.
- `roboticscenter-2026-orcahand` — "Orca Hand: Specs, Pricing & Demo," Robotics Center of Silicon Valley (SVRC). Type: product-page (third-party comparison/aggregator site, mislabels itself in places as an "official" page — treat with caution). URL: https://www.roboticscenter.ai/hardware/orca-hand. Verified: yes, URL resolves and returns content (17 DoF, Feetech STS3215 actuator claim, ~$2K DIY BOM, MIT license).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| imitation-teleop | Teleoperated demonstrations for pen writing, jar opening, liquid pouring, drill use, fidget-spinner spin, cube stacking, plush-toy grasping | christoph-2025-orca | individual-paper |
| imitation-human-video / imitation-teleop | Self-resetting imitation-learning policy (robotic diffusion transformer) run continuously for 7+ hours (~2,000 grasping/pick-and-place cycles) | christoph-2025-orca | individual-paper |
| RL-sim2real | Zero-shot sim-to-real in-hand ball reorientation; 4,096 simulated ORCA hands trained in parallel with an advantage actor-critic (A2C) policy and domain randomization, transferred to the real hand | christoph-2025-orca | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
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

## Conflicts noted
- **Price**: `christoph-2025-orca` reports a self-build "material cost below 2,000 CHF" (~$2,200 USD equivalent at the time of the 2025 paper), and `roboticscenter-2026-orcahand` similarly reports "~$2K BOM (DIY)". By contrast, `robotis-2026-orcahand` lists a fully-assembled, plug-and-play unit at **$4,500 USD** (Dynamixel variant), and `robohorizon-2026-orcalineup` / `robozaps-2026-orcaspecs` describe a 2026 commercial lineup: "orcahand lite" (9 DoF) from $1,500, "orcahand" (17 DoF) at $3,500 (Feetech) / $4,500 (Dynamixel), and "orcahand touch" (17 DoF + dense tactile) from $6,100–$7,100. These are not the same product/bundle (raw BOM/self-assembly cost vs. fully-assembled turnkey unit vs. differing DoF/tactile trims across model years), so no single value was written to `price_usd`/`price_year` in the top fields — it is recorded as `unclear` there and all figures are preserved here instead.
- **Tactile taxel count**: `christoph-2025-orca` (the primary/only source independently verified in full text) documents **5 taxels** — one binary/near-binary FSR per fingertip — on the hand described in the paper. `robohorizon-2026-orcalineup` and `robozaps-2026-orcaspecs` both describe a later "Touch" product variant with **351 taxels per hand** (Hall-effect, full 3D force vector, ~1 mm spatial resolution, 0.1 N sensitivity). This is plausibly a genuine later hardware revision not covered by the arXiv paper, but it could not be confirmed against any first-party ORCA datasheet in this pass, so the top-level `tactile_taxels` field reflects only the paper-verified base/v1 hand (5).
- **Manufacturer/legal identity**: `eth-2025-orcahandsite` and `christoph-2025-orca` describe ORCA as an ETH Zurich Soft Robotics Lab academic project; `robozaps-2026-orcaspecs` describes "ORCA Dexterity, Inc." as a Delaware corporation with a Zurich-based team. Both may be true at different points in the project's timeline (academic project → startup spinout) but this could not be independently confirmed from a single authoritative source.
- **Actuator hardware**: `roboticscenter-2026-orcahand` states actuation is via "Feetech STS3215 serial bus servos ×17 at 3 Mbps" (a single fixed actuator choice), while `github-2025-orcacore` and `robotis-2026-orcahand` indicate the controller/hardware supports **either** Dynamixel or Feetech servo buses (auto-detected), sold as separate SKUs. Not treated as a hard numeric conflict, but noted since one source presents Feetech as the only option.
