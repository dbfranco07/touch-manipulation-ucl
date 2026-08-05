---
hand_name: Figure 03 Hand
manufacturer: Figure AI
year_introduced: 2025
hand_class: unclear
availability: humanoid-integrated
n_dof: unclear
n_doa: unclear
n_fingers: 5
actuation: unclear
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
primary_citation: figure-2025-figure03-blog
spec_source_keys: figure-2025-figure03-blog;figure-2025-figure-mainpage;humanoidapplications-2026-figure03;humanoidpress-2026-figure03db;therobotreport-2026-figure03
notes: Figure 03 hand is a humanoid subsystem, not a purchasable product — no first-party datasheet exists, only a marketing/press blog post (figure.ai/news/introducing-figure-03) plus a thin whole-robot spec table (figure.ai/figure) and third-party aggregator pages. The one number Figure AI states firmly and repeatedly, in its own words, is fingertip tactile sensitivity ("forces as small as three grams of pressure") — this is a detection-threshold/sensitivity claim, NOT a fingertip force-output rating in Newtons, and the two must not be conflated; fingertip_force_n is therefore unclear rather than a unit-converted 3 g figure. Hand DoF count is actively conflicted across secondary sources and is NOT stated anywhere on the two first-party Figure AI pages checked (both fetched in full and searched for any digit + "DoF"/"degrees of freedom" — none found); see Conflicts. Whole-robot payload (20 kg) and mass (61 kg) are published on figure.ai/figure but are robot-level, not hand-only, figures, so payload_kg/mass_g for the hand itself are unclear rather than reusing the robot number. Robotics247 and AI Wiki pages were attempted but returned HTTP 403 and 429 respectively and are excluded from spec_source_keys (not used for any value).
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Figure 03 Hand (subsystem of the Figure 03 humanoid) | figure-2025-figure03-blog |
| manufacturer | Figure AI | figure-2025-figure03-blog |
| year_introduced | 2025 (Figure 03 announced/introduced 2025) | figure-2025-figure03-blog; therobotreport-2026-figure03 |
| n_fingers | 5 (five-finger, human-like hand; "5-finger hands" stated explicitly) | humanoidpress-2026-figure03db |
| tactile_present | yes — "first-generation proprietary tactile sensor" in every fingertip, plus an embedded palm camera per hand | figure-2025-figure03-blog |
| tactile_coverage | fingertip ("integrated into every fingertip"); palm camera is a separate vision sensor, not counted as tactile coverage | figure-2025-figure03-blog |
| tactile sensitivity (not a schema field, recorded for context) | "detect forces as small as three grams of pressure" — a detection threshold, not a force-output rating | figure-2025-figure03-blog; therobotreport-2026-figure03 |
| open_cad_bom | no (no public mechanical files found for the hand; proprietary humanoid subsystem) | figure-2025-figure03-blog |
| sim_model_mjcf / sim_model_urdf | no (no public MuJoCo or URDF model found for this hand) | — |
| menagerie_dir | none (checked local `mujoco_menagerie/` — no directory for Figure 03 or Figure AI) | local repo check |
| (whole-robot, not hand) payload | 20 kg carry payload — robot-level, not a hand grasp rating | figure-2025-figure-mainpage; therobotreport-2026-figure03 |
| (whole-robot, not hand) mass | 61 kg — robot-level | figure-2025-figure-mainpage |
| n_dof (candidate, conflicted, NOT used in frontmatter) | "16 DoF per hand" | humanoidapplications-2026-figure03 |
| n_dof (candidate, conflicted, NOT used in frontmatter) | "20 DOF total (5-finger hands)" — ambiguous whether this means both hands combined or a different counting convention | humanoidpress-2026-figure03db |

## Sources
- `figure-2025-figure03-blog` — Figure AI, "Introducing Figure 03" (official product/press blog post). Type: product-page. URL: https://www.figure.ai/news/introducing-figure-03. Verified: yes (fetched successfully, full text checked twice specifically for any DoF/mass/force numeric spec — none found beyond the 3 g tactile sensitivity claim and 2 kW wireless charging).
- `figure-2025-figure-mainpage` — Figure AI, main "Figure" robot page with a brief spec table (height, weight, payload, runtime, speed). Type: product-page. URL: https://www.figure.ai/figure. Verified: yes (fetched successfully).
- `humanoidapplications-2026-figure03` — Humanoid Applications, "Figure 03 by Figure AI — Specs, Price & Use Cases." Type: product-page (third-party aggregator, not a Figure AI datasheet). URL: https://humanoidapplications.com/robot/figure-03/. Verified: yes (fetched successfully), but treated as secondary/aggregator throughout — its DoF and price figures are not corroborated by any first-party page.
- `humanoidpress-2026-figure03db` — Humanoid.press, "Figure 03 Humanoid Robot" database entry. Type: product-page (third-party aggregator/database). URL: https://www.humanoid.press/database/database-figure-03-humanoid-robot/. Verified: yes (fetched successfully). Note: this page internally states two different whole-robot prices ($20,000 target consumer vs $130,000 in its own specs section) — an internal inconsistency, not resolved by this stub, and irrelevant to hand price_usd (which is unclear regardless since the hand is not sold separately).
- `therobotreport-2026-figure03` — The Robot Report, "Figure AI designs Figure 03 humanoid for AI, home use, and scaling." Type: individual-paper (tech-press, treated as secondary/product-adjacent). URL: https://www.therobotreport.com/figure-ai-designs-figure-03-humanoid-ai-home-use-scaling/. Verified: yes (fetched successfully); confirms no DoF number appears in the article and repeats the 3 g tactile sensitivity claim.
- `robotics247-2026-figure03` — Robotics 24/7, "Figure AI releases Figure 03, its third-generation humanoid robot." Type: product-page (press). URL: https://www.robotics247.com/article/figure_ai_releases_figure_03_its_third_generation_humanoid_robot. Verified: no (WebFetch returned HTTP 403). Not used for any field value.
- `aiwiki-2026-figure03` — AI Wiki, "Figure 03" entry. Type: survey/aggregator (wiki-style secondary compilation). URL: https://aiwiki.ai/wiki/figure_03. Verified: no (WebFetch returned HTTP 429). Not used for any field value; a WebSearch snippet of this page contributed to the general "16 DoF per hand, 44 DoF total-body" claim circulating in press, which is recorded under Conflicts as unverified rather than used as a value.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| VLA/foundation | Figure AI's own blog post states the hand's tactile/vision sensory suite was "purpose-built to bring Helix to life" and is "purpose-built for Figure's proprietary Helix vision-language-action AI model," explicitly tying the Helix VLA model's manipulation/slip-prediction behavior to this hand's tactile sensors. This is a first-party vendor claim, not an independent paper or benchmark result. | figure-2025-figure03-blog | vendor claim (no independent paper found evaluating Helix policies specifically on the Figure 03 hand's tactile stream) |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "laundry, cleaning, and doing dishes, all autonomously" | other | therobotreport-2026-figure03 |
| tactile sensor "sensitive enough to register the weight of a paperclip resting on your finger" / grasping objects "fragile, irregular, or moving" without slipping | grasping | figure-2025-figure03-blog |
| No controlled task-level trial, benchmark, or success-rate figure was found for the Figure 03 hand specifically — the above are marketing/demo phrases, not reported experimental tasks. | — | — |

## Conflicts noted
- **n_dof / DoF counting convention**: `humanoidapplications-2026-figure03` states "16 DoF per hand"; `humanoidpress-2026-figure03db` states "20 DOF total (5-finger hands)" for what appears to describe both hands combined. These are irreconcilable both in raw value (16/hand implies 32 across two hands vs. 20 total implies 10/hand) and in counting convention (per-hand vs. combined), and neither figure is traceable to a first-party Figure AI source: both `figure-2025-figure03-blog` and `figure-2025-figure-mainpage` were fetched in full and searched specifically for any digit adjacent to "DoF"/"degrees of freedom" and neither page contains one. A third figure, "44 DoF total body," also circulates in press/aggregator summaries but is likewise unconfirmed on any first-party page. Per the DoF/DoA definition trap, it is also unclear in all these sources whether "DoF" here means kinematic joints or independent actuators — none specify. Recorded as `unclear` in frontmatter rather than adopting any of the three numbers.
- **payload_kg — hand vs. whole robot**: `figure-2025-figure-mainpage` and `therobotreport-2026-figure03` both publish a 20 kg payload figure, but it is explicitly a whole-robot carry/payload spec, not a per-hand grasp rating. Several tertiary aggregator summaries reuse "20 kg" loosely in sentences about the hands' grasping capability, which risks conflating robot-level payload with hand-level grasp force/payload. Recorded as `unclear` for the hand-specific field rather than reusing the robot number.
- **Whole-robot price internal inconsistency**: `humanoidpress-2026-figure03db` states both "$20,000 (consumer, target, unconfirmed)" and "$130,000" within the same page for the whole robot. Neither is a hand price and neither is used; noted only because it illustrates the noise level in secondary Figure 03 coverage generally. `hand price_usd` remains `unclear` — Figure has not sold or priced the hand as a separable unit.
- **joint_torque_sensing / "proprioceptive force sensing"**: `humanoidapplications-2026-figure03` lists "Proprioceptive force sensing" among the robot's sensor suite, but no source ties this explicitly to hand-joint torque sensors as opposed to arm/leg/body joints. Recorded as `unclear` for the hand rather than assumed.
- **Figure 02 vs Figure 03 hand conflation**: one search-summarized source (via WebSearch aggregation, not independently fetched) claimed "Figure 03 has 9% less mass and significantly less volume than Figure 02" and "actuators run twice as fast," in a whole-body comparison; it is unclear whether any hand-specific number in wider press coverage is actually describing the Figure 02 hand (an earlier, separately documented generation) rather than Figure 03's redesigned hand. No hand-specific Figure 02 vs Figure 03 numeric comparison was found and verifiable, so this is flagged as a risk rather than resolved.
