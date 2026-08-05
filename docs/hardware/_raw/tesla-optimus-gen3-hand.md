---
hand_name: Tesla Optimus Gen 3 hand
manufacturer: Tesla, Inc.
year_introduced: 2025
hand_class: tendon-driven
availability: humanoid-integrated
n_dof: 22
n_doa: 25
n_fingers: 5
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: unclear
mass_g: unclear
repeatability_mm: unclear
control_freq_hz: unclear
comms: unclear
tactile_present: yes
tactile_type: unclear
tactile_coverage: fingertip
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: no
sim_model_urdf: no
menagerie_dir: none
primary_citation: droids-2026-forearm
spec_source_keys: droids-2026-forearm;teslarati-2026-v3patents;basenor-2026-25actuators;wetalktesla-2026-didntwork;gearmusk-2026-handpatent;tesery-2026-v3patents;sawyermerritt-2026-xpost;optimusk-2026-hardware
notes: Not a purchasable product — this is a humanoid subsystem, and price/mass/force figures found in press are for the whole Optimus robot, not the hand alone, so those fields are marked unclear rather than borrowed from the robot-level number. The "22-DoF, 25-actuator, forearm-tendon" architecture comes from international patents (priority date 2024-10-10, the day of Tesla's "We, Robot" event; publicly surfaced/analyzed by tech press starting 2025 and patent text published ~April 2026). Critically, Elon Musk stated in April 2026 that this exact patented hand design "didn't actually work" (rolling-contact finger joints failed durability testing) and that Tesla had already moved to a different, undisclosed hand design by the time the patent published — see wetalktesla-2026-didntwork. So the frontmatter numbers describe a patented design of uncertain relationship to whatever hand actually ships in production Optimus V3/Gen 3 units. year_introduced is likewise fuzzy: patent priority is Oct 2024, but the "Gen 3 hand" as a public-facing concept was reported/discussed through 2025 and only patent-confirmed in 2026; 2025 chosen as the year matching the task's framing of "unveiled 2025," but see Conflicts. No official Tesla datasheet, spec page, or CAD/BOM release was found for the hand in isolation — all sourcing is secondary (patent-analysis tech press and aggregator "spec" blogs), consistent with a component of an unreleased consumer product.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Tesla Optimus Gen 3 hand (also called "Optimus V3 hand") | droids-2026-forearm; teslarati-2026-v3patents |
| manufacturer | Tesla, Inc. | droids-2026-forearm |
| year_introduced | 2025 (patent priority 2024-10-10; patent text published/publicly analyzed April 2026 — see Conflicts) | teslarati-2026-v3patents; gearmusk-2026-handpatent (patent filing-date search) |
| hand_class | tendon-driven (tensile member/cables through palm, tendon-pull architecture, explicit design claim, not inferred from "biomimetic" language alone) | droids-2026-forearm; teslarati-2026-v3patents; basenor-2026-25actuators |
| availability | humanoid-integrated (not sold standalone; component of an unreleased consumer humanoid) | droids-2026-forearm |
| n_dof | 22 (4 DoF per finger x 5 fingers = 20, + 2 DoF wrist = 22, per patent text) | droids-2026-forearm; teslarati-2026-v3patents; gearmusk-2026-handpatent |
| n_doa | 25 linear actuators per forearm/hand (23 driving the hand, 2 driving the wrist), per Musk's public statement and matching patent filings | basenor-2026-25actuators; gearmusk-2026-handpatent |
| n_fingers | 5 | droids-2026-forearm |
| actuation | tendon-remote (actuators relocated to the forearm; 3 flexible control cables/tendons per finger run from forearm actuators through the wrist into the finger segments) | droids-2026-forearm; teslarati-2026-v3patents; gearmusk-2026-handpatent |
| tactile_present | yes (fingertip force-feedback sensors reported to give real-time grip-pressure data, used in egg/glass-vial handling demos) | optimusk-2026-hardware (aggregator, search-snippet only — see Verified: no) |
| tactile_coverage | fingertip (sensors specifically described as embedded "in each fingertip") | optimusk-2026-hardware |
| open_cad_bom | no (no public mechanical files found; only patent drawings, which are not a released BOM/CAD package) | droids-2026-forearm |
| sim_model_mjcf | no (no public MJCF found) | — |
| sim_model_urdf | no (no public URDF found) | — |
| menagerie_dir | none (checked locally in `mujoco_menagerie/`; no directory exists for this hand) | local repo check |

All other frontmatter fields (backdrivable, joint_torque_sensing, fingertip_force_n, payload_kg, mass_g, repeatability_mm, control_freq_hz, comms, tactile_type, tactile_taxels, price_usd, price_year) are `unclear` — no source found across 8+ searches and 5 direct fetches that stated these for the hand specifically (as opposed to the whole robot, or not at all). See notes for the one partially-contradicted exception (joint_torque_sensing).

## Sources
- `droids-2026-forearm` — Droids (Substack), "The Forearm Is the New Hand: Inside Tesla's Optimus V3 Patents." Type: product-page (patent-analysis tech journalism, treated as secondary). URL: https://droids.substack.com/p/the-forearm-is-the-new-hand-inside. Verified: yes (fetched successfully).
- `teslarati-2026-v3patents` — Teslarati, "Tesla Optimus V3 hand and arm details revealed in new patents." Type: product-page (patent-analysis tech press). URL: https://www.teslarati.com/tesla-optimus-v3-hand-arm-details-revealed-new-patents/. Verified: yes.
- `basenor-2026-25actuators` — Basenor, "Tesla Optimus Gen 3 Hand Patents Revealed: 25 Actuators, 22 DoF." Type: product-page (aggregator/trade blog). URL: https://www.basenor.com/blogs/news/tesla-optimus-gen-3-hand-patents-revealed-25-actuators-22-dof. Verified: yes.
- `wetalktesla-2026-didntwork` — We Talk Tesla, "Tesla Filed a Patent for the Optimus V3 Hand, Then Elon Musk Said It 'Didn't Actually Work'" (2026-04-20). Type: product-page (tech press, reporting a Musk statement). URL: https://wetalktesla.com/2026/04/20/tesla-filed-patent-optimus-v3-hand-then-elon/. Verified: yes.
- `gearmusk-2026-handpatent` — Gear Musk, "Tesla Optimus V3 Robot Hand Patent Reveals Tendon-Driven, Human-Like Finger Architecture" (2026-04-17). Type: product-page (tech press). URL: https://gearmusk.com/2026/04/17/optimus-v3-hand-patent/. Verified: yes.
- `tesery-2026-v3patents` — Tesery, "Tesla Optimus V3 Hand & Arm Patents Revealed: 22-DoF Tendon-Driven Architecture, Wrist Crosstalk Solution & Production-Ready Design Explained." Type: product-page (trade blog). URL: https://www.tesery.com/blogs/news/teslas-next-leap-optimus-v3s-revolutionary-hand-and-arm-design-revealed-in-new-patents. Verified: no (WebSearch snippet only, not independently fetched). Used only as corroboration of the 22-DoF/tendon claim already backed by verified sources, never as sole support.
- `sawyermerritt-2026-xpost` — Sawyer Merritt (X/Twitter), post describing the Optimus V3 hand patent (4 DoF/finger, 2 DoF wrist, 3 tendons/finger, forearm-mounted actuators). Type: product-page (social-media commentary on the patent, not the patent itself). URL: https://x.com/SawyerMerritt/status/2044794231303123033. Verified: no (X content not fetchable by this tool; relied on WebSearch snippet). Used only as corroboration, never as sole support.
- `optimusk-2026-hardware` — optimusk.blog, "Tesla Optimus Hardware: Actuators, Hands & Sensors (2026)." Type: product-page (SEO/aggregator blog, lowest-trust tier used here). URL: https://optimusk.blog/blog/tesla-optimus-hardware-specs/. Verified: no (WebSearch snippet only). This is the sole source for the "yes" tactile/torque-sensing claims noted in provenance — per the rule that a Verified:no source cannot be the sole support for a numeric/categorical cell, `tactile_type` and `joint_torque_sensing` are recorded as `unclear` in the frontmatter despite this claim; `tactile_present`/`tactile_coverage` are corroborated by the broader pattern of egg/glass-handling demo coverage (Musk public statements, reported across multiple outlets) and so are kept as sourced values with this caveat flagged.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual-paper, survey, or even detailed product-page evidence of a specific learning/control method (RL, imitation, teleop, etc.) applied to the Gen 3 hand was found. Press coverage describes qualitative demo outcomes (egg handling, laundry folding) attributed to Tesla's general Optimus AI stack, not a hand-specific learning method with citable detail. | — | — |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "handle objects as delicate as an egg or a glass vial without crushing them" | grasping | optimusk-2026-hardware (WebSearch synthesis; aggregator, not independently verified) |
| laundry-folding demonstration ("very good" tactile sensing per Tesla board chair Robyn Denholm) | deformable | optimusk-2026-hardware (WebSearch synthesis; aggregator, not independently verified) |
| "over 3,000 discrete manipulation tasks" (marketing claim, no task list given) | other | droids-2026-forearm (WebSearch synthesis) |

## Conflicts noted
- **n_dof composition / whether wrist is included in "22"**: Most sources (droids-2026-forearm, teslarati-2026-v3patents, gearmusk-2026-handpatent) describe 22 total as 4 DoF/finger x5 = 20, + 2 wrist DoF = 22 (wrist included in the 22). At least one WebSearch synthesis pass phrased it as "22 DoF in the hand, plus wrist DoF" (wrist DoF additional, implying the true total could exceed 22) and another pass described "22 degrees of freedom in the hand alone, plus an additional 3 DoF in the wrist and forearm, for a combined 25 DoF per arm." These are inconsistent with each other and with the majority reading. Frontmatter uses the majority reading (22 = fingers + wrist combined) but this is a live definitional discrepancy (the joints-before-coupling vs. after-coupling trap the schema warns about), not resolved here.
- **n_dof (22) vs n_doa (25)**: 25 actuators is reported to drive only 22 kinematic DoF (23 hand actuators for 20 finger DoF, 2 wrist actuators for 2 wrist DoF) — i.e., DoA slightly exceeds DoF for the fingers specifically (23 actuators for 20 finger DoF), which is unusual (overactuation/redundant tensioning in a tendon system, e.g. antagonistic pairs) rather than the more typical underactuation (DoA < DoF) pattern. Recorded as reported (basenor-2026-25actuators, gearmusk-2026-handpatent) without resolving the mechanism.
- **Whether this design ships at all**: The patented 22-DoF/25-actuator/tendon-in-forearm architecture is the only technically detailed description available, but Musk stated in April 2026 (per wetalktesla-2026-didntwork) that this design "didn't actually work" (rolling-contact finger joints failed durability testing) and that Tesla had already switched to a different, undisclosed hand design before the patent was even published. Gearmusk (gearmusk-2026-handpatent) instead argues the patent "strongly suggests" it IS what's headed to production. These two tech-press sources directly contradict each other on production status; neither is a first-party Tesla statement confirming or denying, only reported paraphrases of Musk's remarks. Recorded as an open conflict, not resolved.
- **year_introduced**: Patent priority date is 2024-10-10 (Tesla's "We, Robot" event). Tech press treats the "Gen 3 hand" as a 2025 development (progressive disclosure across 2025 earnings calls and events) but the only technical patent text was published and analyzed in April 2026, and a "V3 hand" shown at the 2025 Annual Shareholder Meeting was later admitted by Musk to actually be a Gen 2 (V2) component, not V3. No single year cleanly represents "introduction." 2025 used in frontmatter per the task's own framing ("unveiled 2025"); flagged here as contestable given the above.
- **joint_torque_sensing**: One low-trust aggregator (optimusk-2026-hardware, Verified: no) claims "every actuator includes a joint torque sensor." No independently-fetched, higher-trust source (droids-2026-forearm, teslarati-2026-v3patents, gearmusk-2026-handpatent — all fetched directly) mentions torque sensing at all; two of them explicitly note it was "not disclosed" in the material they reviewed. Frontmatter records `unclear` per the rule that a Verified:no source cannot solely support a field value.
