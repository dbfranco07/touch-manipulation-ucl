---
hand_name: Wonik Allegro Hand V5
manufacturer: Wonik Robotics
year_introduced: 2024
hand_class: fully-actuated-rigid
availability: research-product
n_dof: 9
n_doa: 9
n_fingers: 3
actuation: BLDC-direct
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: 12
mass_g: 1050
repeatability_mm: unclear
control_freq_hz: 500
comms: CAN
tactile_present: yes
tactile_type: capacitive
tactile_coverage: fingertip
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: no
sim_model_urdf: no
menagerie_dir: none
primary_citation: wonik-2026-v5-3f-productpage
spec_source_keys: wonik-2026-v5-3f-productpage;wonik-2026-v5plusproductpage;wonikrobotics-git-2026-v5-ros1-readme;wonikrobotics-git-2026-v5-windows3f-readme;humanoidguide-2026-v5-productpage;mybotshop-2026-v5-listing;mybotshop-2026-v5plus-listing;wonikrobotics-2026-newsroom;menagerie-wonik-allegro-readme
notes: >
  BIGGEST FINDING, contradicting the framing this task started with: the
  product Wonik Robotics itself names, unqualified, "Allegro Hand V5" (vendor
  page idx=3, also branded "AH V5(3F)") is a **3-finger, 9-DoF** hand — fewer
  fingers and fewer DoF than V4 (4-finger, 16-DoF), not a "5-finger,
  higher-DoF redesign." The 4-finger/16-DoF product that IS DoF-parallel to
  V4 is a *separate* SKU Wonik calls "Allegro Hand V5 Plus" (vendor page
  idx=4, "AH V5(4F Plus)") — already partially captured in the V4 stub's
  "V5 / V5 Plus deltas" side-table (wonik-2026-v5plusproductpage, reused here
  verbatim, same URL, same document). A third SKU, "Allegro Hand V5 Sense,"
  launched per Wonik's own newsroom in late May 2026 (wonikrobotics-2026-newsroom),
  with no independent spec page found in this pass — not covered by any field
  in this row, flagged as a gap.
  This row is written for the literal, unqualified "V5" (3F) product, since
  that is the name Wonik's own site assigns without a suffix. Anyone citing
  "Allegro Hand V5" without saying which SKU is ambiguous among three
  current Wonik products (V5, V5 Plus, V5 Sense) — see Conflicts noted.
  V4->V5(3F) delta: finger count 4->3, DoF 16->9, mass ~1080g->1050g (roughly
  flat), payload 5kg->12kg (higher, though V5 page phrase "depending on
  measurement method" undercuts precision), control frequency 333Hz->500Hz
  (comms stays CAN both generations), tactile sensing optional/third-party
  retrofit-only on V4 -> standard factory-fitted 360-degree fingertip
  pressure sensor on V5. Actuation family (BLDC/DC motor, gear-reduced,
  no tendons) is unchanged. One official Wonik GitHub README
  (wonikrobotics-git-2026-v5-ros1-readme, for the 4F/Plus variant) states
  "From V5, the hand is fully based on torque controller" — a real
  control-architecture change from V4's current-control scheme — but no
  source explicitly states a dedicated joint torque *sensor* (as opposed to
  a torque-control *mode* derived from motor current, same ambiguity as the
  V4 stub flagged), so joint_torque_sensing is still recorded `unclear` per
  the no-inference rule.
  Price: no first-party price found for any V5 SKU; Wonik's own pages and
  the reseller mybotshop.de both show "price on request" for the plain V5
  (3F). A third-party aggregator (humanoid.guide) lists "$11,000 USD" under
  a page titled "Allegro Hand V5," but every spec on that page (16 DoF, 4
  fingers, 1.024 kg, 15 kg payload) matches V5 Plus, not V5(3F) — so this
  price cannot be trusted as this row's price even before considering it is
  not vendor-sourced. mybotshop.de separately lists a real transactional
  price of EUR 25,599.00 for "Allegro Hand V5 Plus w/ Fingertip Sensor"
  (2026, reseller price, not Wonik's own) — again the wrong SKU for this row.
  Both left as context in Conflicts noted, not assigned to any field.
  year_introduced (2024) is low confidence: derived only from a WebFetch
  summary of Wonik's newsroom page describing a "Product Feature (March 26,
  2024)" item about grip-strength adjustment; no dedicated "V5 launch"
  press release with a clean date was found in this pass.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Wonik Allegro Hand V5 (base/3F SKU) | wonik-2026-v5-3f-productpage |
| manufacturer | Wonik Robotics (Seoul, South Korea) | wonik-2026-v5-3f-productpage |
| year_introduced | 2024 (low confidence, see notes) | wonikrobotics-2026-newsroom |
| hand_class | fully-actuated-rigid (9 independently controlled joints, no stated underactuation) | wonik-2026-v5-3f-productpage |
| n_dof | 9 (3 fingers x 3 DoF each, page states "9 (Active)") | wonik-2026-v5-3f-productpage |
| n_doa | 9 (page phrasing "9 (Active)" and third-party paraphrase "9 independent current-controlled joints" both imply n_dof = n_doa, no underactuation) | wonik-2026-v5-3f-productpage; humanoidguide-2026-v5-productpage |
| n_fingers | 3 (this is the key V4->V5 delta — see notes) | wonik-2026-v5-3f-productpage; mybotshop-2026-v5-listing |
| actuation | BLDC-direct (DC motor per joint, gear ratios 288.35:1 / 159.59:1, no tendons) | wonik-2026-v5-3f-productpage |
| backdrivable | unclear | wonik-2026-v5-3f-productpage |
| joint_torque_sensing | unclear — "torque controller" / "torque-controlled joints" language describes a control mode, not a confirmed dedicated torque sensor (same ambiguity noted on the V4 stub) | wonikrobotics-git-2026-v5-ros1-readme; wonik-2026-v5-3f-productpage |
| fingertip_force_n | unclear | wonik-2026-v5-3f-productpage |
| payload_kg | 12 ("depending on measurement method") | wonik-2026-v5-3f-productpage |
| mass_g | 1050 | wonik-2026-v5-3f-productpage |
| repeatability_mm | unclear | wonik-2026-v5-3f-productpage |
| control_freq_hz | 500 (CAN) | wonik-2026-v5-3f-productpage; humanoidguide-2026-v5-productpage; mybotshop-2026-v5-listing |
| comms | CAN | wonik-2026-v5-3f-productpage |
| tactile_present | yes (standard equipment, unlike V4 where it was optional/third-party) | wonik-2026-v5-3f-productpage |
| tactile_type | capacitive (described as "capacitive pressure sensor via air pressure"; a separate search summary instead used "pneumatic," see Conflicts) | wonik-2026-v5-3f-productpage |
| tactile_coverage | fingertip (360-degree omnidirectional per fingertip) | wonik-2026-v5-3f-productpage |
| tactile_taxels | unclear (no taxel count published, only "360-degree omnidirectional" described qualitatively) | wonik-2026-v5-3f-productpage |
| price_usd | unclear (no vendor price; "on request" on both the official page and the reseller listing for this SKU; see notes for why the $11,000 and EUR 25,599 figures found elsewhere do not apply to this SKU) | wonik-2026-v5-3f-productpage; mybotshop-2026-v5-listing |
| price_year | unclear | n/a |
| open_cad_bom | no (only URDF/xacro + meshes found in official GitHub repos, no BOM or manufacturing drawings) | wonikrobotics-git-2026-v5-ros1-readme |
| sim_model_mjcf | no (no public MJCF found for any V5 SKU) | n/a |
| sim_model_urdf | no for this SKU specifically — Wonik's official 3-finger repo (windows-v5-3Finger) ships only Windows control software, no URDF; a public URDF does exist but only for the separate 4F/Plus SKU (wonikrobotics-git-2026-v5-ros1-readme, master-4finger branch) | wonikrobotics-git-2026-v5-windows3f-readme; wonikrobotics-git-2026-v5-ros1-readme |
| menagerie_dir | none (mujoco_menagerie's `wonik_allegro/README.md`, read locally, states in its own title "Allegro Hand V3 Description (MJCF)" — it is neither V4 nor V5) | menagerie-wonik-allegro-readme |
| primary_citation | wonik-2026-v5-3f-productpage | — |

## Sources
- `wonik-2026-v5-3f-productpage` — Wonik Robotics, "Allegro Hand V5" (3-finger/9-DoF) product/spec page. Type: product-page. URL: https://www.allegrohand.com/sub/product/p.php?idx=3 . Verified: yes (fetched successfully).
- `wonik-2026-v5plusproductpage` — Wonik Robotics, "Allegro Hand V5 Plus" (4-finger/16-DoF) product/spec page. Type: product-page. URL: https://www.allegrohand.com/sub/product/p.php?idx=4 . Verified: yes (same document as the key of this name in the V4 stub, reused per instructions). Used here only for the V4-vs-V5-Plus DoF/finger-count contrast in notes, not for any primary field value of this row's 3F SKU.
- `wonikrobotics-git-2026-v5-ros1-readme` — Wonik Robotics (official GitHub org), `allegro_hand_ros_v5` repository README, "Official Code Repository for controlling the Allegro Hand V5(4F) on ROS1." Type: datasheet (official repo README, source assets). URL: https://github.com/Wonikrobotics-git/allegro_hand_ros_v5 . Verified: yes. Quotes: "This is the official release to control Allegro Hand V5 with ROS1 (Only V5 supported, V4 is not supported)"; "From V5, the hand is fully based on torque controller."
- `wonikrobotics-git-2026-v5-windows3f-readme` — Wonik Robotics (official GitHub org), `allegro_hand_windows-v5-3Finger` repository README. Type: datasheet (official repo README). URL: https://github.com/Wonikrobotics-git/allegro_hand_windows-v5-3Finger . Verified: yes. Quote: "This application is lightweight control and communication software for the Allegro Hand (AH) V5 3Finger using Windows." Contains no URDF.
- `humanoidguide-2026-v5-productpage` — Humanoid.guide, "Allegro Hand V5 - Wonik Robotics" product listing (third-party aggregator/directory, not Wonik). Type: product-page (aggregator). URL: https://humanoid.guide/product/allegro-hand-v5/ . Verified: yes (fetched), but flagged low-trust: every spec on the page (16 DoF, 4 fingers, 1.024 kg, 15 kg payload, "$11,000 USD") matches the V5 Plus SKU, not the plain V5 this page claims to describe — internally inconsistent, not used for any numeric field of this row.
- `mybotshop-2026-v5-listing` — MYBOTSHOP GmbH, "Allegro Hand V5" reseller listing. Type: product-page (reseller). URL: https://www.mybotshop.de/Allegro-Hand-V5_1 . Verified: yes. Price shown as "Precio a petición" (price on request) — confirms `unclear`, not a number.
- `mybotshop-2026-v5plus-listing` — MYBOTSHOP GmbH, "Allegro Hand V5 Plus w/ Fingertip Sensor" reseller listing. Type: product-page (reseller). URL: https://www.mybotshop.de/Allegro-Hand-V5-Plus-w-Fingertip-Sensor_1 . Verified: yes. Lists EUR 25,599.00 — real reseller price, but for the V5 Plus SKU, not this row's 3F SKU; recorded in notes only, not assigned to `price_usd`.
- `wonikrobotics-2026-newsroom` — Wonik Robotics, official homepage/newsroom. Type: product-page (vendor news). URL: https://wonikrobotics.com/en/ . Verified: yes (fetched). Items found: V5 Plus Minister's Award (2026-07-08), V5 Sense market launch (late May 2026), V5 Plus research recognized at RSS 2026 / CVPR 2026 (no paper title/link recovered), and an earlier "Product Feature" dated 2024-03-26 used here as the low-confidence basis for `year_introduced`.
- `menagerie-wonik-allegro-readme` — Google DeepMind, `mujoco_menagerie/wonik_allegro/README.md`, read locally from this repository checkout. Type: datasheet (local ground truth). URL: https://github.com/google-deepmind/mujoco_menagerie/blob/main/wonik_allegro/README.md . Verified: yes (read directly from disk at `/Users/deomary/projects/touch-manipulation-ucl/mujoco_menagerie/wonik_allegro/README.md`). Title reads "Allegro Hand V3 Description (MJCF)" — i.e. this Menagerie model is neither V4 nor V5.
- `originofbots-2026-v5-spec` — OriginOfBots, "Allegro Hand V5 by Wonik Robotics (2025) Specs & Review." Type: product-page (aggregator). URL: https://www.originofbots.com/humanoid-robot-hand/allegro-hand-v5-by-wonik-robotics-robot-hand-specifications . Verified: no (WebFetch returned HTTP 429 on the only attempt in this pass). Not used for any field value.
- `notmahi-2025-allegro-v5-pyapi` — notmahi, `allegro-hand-v5` GitHub repository, "A pure Python library for controlling Allegro Hand V5 robotic hand without ROS dependencies." Type: datasheet (unofficial third-party repo, contains URDF meshes for the 4-finger configuration). URL: https://github.com/notmahi/allegro-hand-v5 . Verified: yes (fetched), but third-party/unofficial — not used to justify `sim_model_urdf: yes` for this row (which is scoped to the 3F SKU and to first-party sources).

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual paper or preprint found in this pass that explicitly states use of an Allegro Hand **V5** (any SKU). Wonik's own newsroom mentions V5 Plus-related research was "accepted to RSS 2026" and "recognized at CVPR 2026," but no paper title, author, or arXiv ID could be recovered to confirm the claim or check which V5 SKU (if any) it used — so nothing is cited here rather than guessing. | wonikrobotics-2026-newsroom (lead only, not a citable paper) | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| unclear — no paper-level task evaluation found for any V5 SKU in this pass. Wonik's own social-media material for "Allegro Hand V5 Sense" shows "bottle opening and cabinet door manipulation" demos (per newsroom summary), but this is vendor marketing footage, not a reported task/trial in a paper, and V5 Sense is a third SKU this row does not otherwise cover. | — | wonikrobotics-2026-newsroom (marketing demo only, not a task-category-worthy source) |

## Conflicts noted
- **Which product is "V5"?** This is the central ambiguity of this row. Wonik's own site names three current products with "V5" in the name: plain "Allegro Hand V5" = 3-finger, 9-DoF (`wonik-2026-v5-3f-productpage`, idx=3); "Allegro Hand V5 Plus" = 4-finger, 16-DoF, DoF-parity with V4 (`wonik-2026-v5plusproductpage`, idx=4); "Allegro Hand V5 Sense," launched ~May 2026 per `wonikrobotics-2026-newsroom`, with no independent spec page found. This row covers only the plain/3F SKU. Any paper or aggregator that says "Allegro Hand V5" without a suffix is ambiguous among all three and should not be assumed to mean this row's SKU.
- **n_fingers / n_dof, V5(3F) vs. V5 Plus.** 3 fingers / 9 DoF (`wonik-2026-v5-3f-productpage`) vs. 4 fingers / 16 DoF (`wonik-2026-v5plusproductpage`). Both first-party, both current products sold in parallel — not a resolvable conflict, a genuine product-line split.
- **Tactile sensor description: "capacitive" vs. "pneumatic."** WebFetch extractions of the official V5(3F)/V5 Plus product pages describe the tactile sensor as a "capacitive pressure sensor via air pressure" (`wonik-2026-v5-3f-productpage`), while a separate WebSearch summary of the same product line used the word "pneumatic tactile sensors." Both may describe the same underlying air-pressure-based capacitive mechanism worded differently by different extraction passes, or may reflect a real terminology inconsistency on Wonik's own materials — not resolved here, recorded as `capacitive` per the direct WebFetch of the primary source page.
- **Price, cross-SKU contamination.** A third-party aggregator (`humanoidguide-2026-v5-productpage`) lists "$11,000 USD" on a page titled "Allegro Hand V5," but every other spec on that same page (16 DoF, 4 fingers, 1.024 kg mass, 15 kg payload) matches V5 Plus, not the 3F SKU — the aggregator appears to have conflated the two products under one title. Separately, `mybotshop-2026-v5plus-listing` shows a real reseller price of EUR 25,599.00, explicitly for V5 Plus (not this row's SKU). Neither figure is assigned to `price_usd` in this row.
- **Menagerie identity.** The V4 stub (`wonik-allegro-hand.md`) leaves `menagerie_dir` as `TBD-local` rather than committing to "V4." Reading the Menagerie README directly (`menagerie-wonik-allegro-readme`) shows the model is self-described as **V3**, not V4 or V5 — worth flagging back against the V4 stub, since neither the V4 nor this V5 row can correctly claim that Menagerie directory once this is accounted for.
- **year_introduced.** Recorded as 2024 only on the strength of a WebFetch-summarized "Product Feature" dated 2024-03-26 on Wonik's newsroom page — no dedicated launch press release with an explicit "V5 launched in [year]" statement was found. Low confidence, flagged rather than stated as fact.
