---
hand_name: Sharpa Wave
manufacturer: Sharpa Robotics (Sharpa)
year_introduced: 2025
hand_class: fully-actuated-rigid
n_dof: 22
n_doa: 22
n_fingers: 5
actuation: unclear
backdrivable: unclear
joint_torque_sensing: yes
fingertip_force_n: 20
payload_kg: 40
mass_g: 1200
repeatability_mm: 1
control_freq_hz: 500
comms: Ethernet (Gigabit Ethernet per one source)
tactile_present: yes
tactile_type: vision-based
tactile_coverage: fingertip
tactile_taxels: 1000
price_usd: 50000
price_year: 2026
open_cad_bom: partial
sim_model_mjcf: TBD-local
sim_model_urdf: yes
menagerie_dir: TBD-local
primary_citation: sharpa-2026-wave-product-page
spec_source_keys: sharpa-2026-wave-product-page;cnx-2026-sharpawave;humanoidsdaily-2025-sharpawave-shipping;prnewswire-2025-sharpa-mass-production;sharpa-robotics-github-urdf-usd-xml
notes: Slot-1 hand choice — Sharpa Wave was picked over Linker Hand for this slot. Rationale in report. Actuation type (servo/BLDC/tendon) is never stated on any source found; marked unclear rather than inferred from "isomorphic architecture" language. Mass and tactile force-range figures conflict between the vendor page and CNX Software's write-up (see Conflicts). Price is third-hand (36kr interview, relayed via CNX) rather than a vendor list price — flagged, not silently trusted.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Sharpa Wave | sharpa-2026-wave-product-page |
| manufacturer | Sharpa Robotics | sharpa-2026-wave-product-page; humanoidsdaily-2025-sharpawave-shipping |
| year_introduced | 2025 (announced Oct 16 2025; mass production Dec 2025) | humanoidsdaily-2025-sharpawave-shipping; prnewswire-2025-sharpa-mass-production |
| hand_class | fully-actuated-rigid (22 active DoF, no stated underactuation) | sharpa-2026-wave-product-page |
| n_dof | 22 | sharpa-2026-wave-product-page; cnx-2026-sharpawave |
| n_doa | 22 (described as "22 active DoF" — DoF and DoA appear equal) | sharpa-2026-wave-product-page |
| n_fingers | 5 (five-finger, isomorphic/human-mirroring design) | cnx-2026-sharpawave |
| joint_torque_sensing | yes ("each digit includes a tactile sensor and a torque sensor") | cnx-2026-sharpawave |
| fingertip_force_n | 20 (max active fingertip force) | sharpa-2026-wave-product-page; cnx-2026-sharpawave; humanoidsdaily-2025-sharpawave-shipping |
| payload_kg | 40 | sharpa-2026-wave-product-page |
| mass_g | 1200 (see conflict with CNX's 1300 g) | sharpa-2026-wave-product-page (via search summary); humanoidsdaily-2025-sharpawave-shipping |
| repeatability_mm | 1 (±1 mm fingertip position repeatability) | cnx-2026-sharpawave |
| control_freq_hz | 500 | cnx-2026-sharpawave |
| comms | Ethernet / Gigabit Ethernet | humanoidsdaily-2025-sharpawave-shipping; cnx-2026-sharpawave |
| tactile_present | yes (Dynamic Tactile Array, DTA) | sharpa-2026-wave-product-page |
| tactile_type | vision-based (miniature camera per fingertip + pressure taxels, described as combining "video-like and pressure-based feedback") | sharpa-2026-wave-product-page |
| tactile_coverage | fingertip | sharpa-2026-wave-product-page |
| tactile_taxels | >1000 per fingertip | sharpa-2026-wave-product-page; humanoidsdaily-2025-sharpawave-shipping |
| price_usd | 50000 (third-hand, from a 36kr interview relayed by CNX — not a vendor list price) | cnx-2026-sharpawave |
| price_year | 2026 | cnx-2026-sharpawave |
| open_cad_bom | partial (URDF + STL meshes public on GitHub; no BOM, no manufacturing drawings found) | sharpa-robotics-github-urdf-usd-xml |
| sim_model_urdf | yes (public URDF/USD/XML repo) | sharpa-robotics-github-urdf-usd-xml |
| notes | see above | — |

## Sources
- `sharpa-2026-wave-product-page` — Sharpa, "Sharpa Wave" product page. Type: product-page. URL: https://www.sharpa.com/pages/wave. Verified: yes (fetched successfully).
- `cnx-2026-sharpawave` — CNX Software, "Sharpa Wave is a high-end dexterous robotic hand with 22 DoF, high-sensitivity dynamic tactile array" (2026-06-02). Type: individual-paper (tech press, treated as secondary/product-adjacent). URL: https://www.cnx-software.com/2026/06/02/sharpa-wave-high-end-dexterous-robotic-hand-with-22-dof-high-sensitivity-dynamic-tactile-array/. Verified: yes.
- `humanoidsdaily-2025-sharpawave-shipping` — Humanoids Daily, "Sharpa Robotics Begins Shipping Its SharpaWave Hand, Targeting Human-Level Tactile Sensing." Type: product-page (press/trade coverage). URL: https://www.humanoidsdaily.com/news/sharpa-robotics-begins-shipping-sharpawave-dexterous-hand. Verified: yes.
- `prnewswire-2025-sharpa-mass-production` — PR Newswire, "AI Robotmaker Sharpa Reaches Key Milestone With Mass Production of World's Most Advanced Human-Sized Robotic Hand." Type: product-page (press release). URL: https://www.prnewswire.com/news-releases/ai-robotmaker-sharpa-reaches-key-milestone-with-mass-production-of-worlds-most-advanced-human-sized-robotic-hand-302643434.html. Verified: yes.
- `sharpa-robotics-github-urdf-usd-xml` — Sharpa Robotics, `sharpa-urdf-usd-xml` GitHub repository. Type: datasheet (source assets, not prose spec sheet). URL: https://github.com/sharpa-robotics/sharpa-urdf-usd-xml. Verified: yes.
- `fabbaloo-2026-sharpawave` — Fabbaloo, "SharpaWave: The Robotic Hand that is the Wave of the Future for 3D Printing." Type: product-page. URL: https://www.fabbaloo.com/news/sharpawave-the-robotic-hand-that-is-the-wave-of-the-future-for-3d-printing. Verified: no (WebFetch returned HTTP 403; URL not confirmed resolvable by this tool, though it appeared in search results). Not used for any field value.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual-paper or survey evidence of a specific learning method being run on Sharpa Wave was found in this pass (hand is very new, shipped end of 2025 / early 2026). | — | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| unclear — no task-level evaluation found in vendor/press material beyond generic "grasping, manipulating, and tool use" marketing language, not a specific reported task/trial | — | — |

## Conflicts noted
- **Mass**: 1200 g (Sharpa product-page figure, also repeated by Humanoids Daily) vs 1300 g (CNX Software write-up). Both `sharpa-2026-wave-product-page`/`humanoidsdaily-2025-sharpawave-shipping` vs `cnx-2026-sharpawave`.
- **Tactile force-detection range / sensitivity**: one WebFetch pass of the Sharpa product page returned "force detection range of 0-50 N and sensitivity of 0.02 N"; a separate search-summary pass of the same claims (and Humanoids Daily's paraphrase) reported "pressure sensitivity of 0.005 N across a 0-30 N range." Both readings trace to `sharpa-2026-wave-product-page`, but the two extractions disagree — flagged rather than resolved. Fingertip taxel count (>1000 per fingertip) and fingertip force (20 N) were consistent across both extractions and independently corroborated by `cnx-2026-sharpawave` and `humanoidsdaily-2025-sharpawave-shipping`.
- **Manufacturer HQ**: PR Newswire framing implies a Shanghai/China-linked "AI Robotmaker" narrative and CNX references a Shanghai office-visit-only availability, while one search summary described Sharpa as "Singapore-headquartered." Not resolved; recorded as `unclear` beyond the company name itself.
