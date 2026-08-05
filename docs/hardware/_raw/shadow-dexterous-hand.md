---
hand_name: Shadow Dexterous Hand (E series)
manufacturer: Shadow Robot Company
year_introduced: 2005
hand_class: tendon-driven
n_dof: 24
n_doa: 20
n_fingers: 5
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: yes
fingertip_force_n: unclear
payload_kg: 5
mass_g: 4300
repeatability_mm: unclear
control_freq_hz: 1000
comms: EtherCAT
tactile_present: optional
tactile_type: force-torque-only
tactile_coverage: fingertip
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: TBD-local
sim_model_urdf: TBD-local
menagerie_dir: TBD-local
primary_citation: shadow-2021-datasheet
spec_source_keys: shadow-2021-datasheet;shadow-2026-productpage;wikipedia-2026-shadowhand;lin-2025-iopreview;andrychowicz-2018-inhand;openai-2019-rubiks
notes: >
  Two conflicting DoF/DoA conventions found across sources — see Conflicts noted.
  "Tactile" here refers to the standard Pressure Sensor Tactile (PST) fitted at
  each fingertip, one region per fingertip, resampled at 500 Hz / 11-bit; this is
  force-sensing rather than a spatial taxel array, hence tactile_type =
  force-torque-only and tactile_taxels = unclear (no taxel count published for
  PST — it is a single-region sensor, not an array). BioTac (SynTouch) and the
  newer "Shadow Tactile Fingertips (STF)" are available as fitted options — up to
  5 per hand per the current product page — which would change tactile_type to
  capacitive/other if selected; not treated as standard here per the
  `optional` = add-on SKU rule.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Shadow Dexterous Hand (E series) | shadow-2021-datasheet |
| manufacturer | Shadow Robot Company | shadow-2021-datasheet |
| year_introduced | 2005 (first commercial release; E-series EtherCAT variant is a later revision, exact year unclear) | wikipedia-2026-shadowhand |
| hand_class | tendon-driven | shadow-2021-datasheet |
| n_dof | 24 (24 "movements"/joints per datasheet: thumb 5 joints, each finger 4 joints, wrist 2) | shadow-2021-datasheet; andrychowicz-2018-inhand |
| n_doa | 20 (20 Smart Motor / agonist-antagonist tendon pairs) | shadow-2021-datasheet; andrychowicz-2018-inhand |
| n_fingers | 5 | shadow-2021-datasheet |
| actuation | tendon-remote (20 "Smart Motor" modules in the forearm/base driving Spectra tendons via Maxon motors) | shadow-2021-datasheet |
| backdrivable | unclear — not stated in datasheet; tendon-driven with force-controllable tendons but not documented as backdrivable | shadow-2021-datasheet |
| joint_torque_sensing | yes — per-tendon force sensor (~30 mN resolution) at each Smart Motor, used for torque/force control | shadow-2021-datasheet |
| fingertip_force_n | unclear | shadow-2021-datasheet |
| payload_kg | 5 (rated power-grasp hold) | shadow-2021-datasheet |
| mass_g | 4300 (hand + forearm) | shadow-2021-datasheet; lin-2025-iopreview |
| repeatability_mm | unclear | shadow-2021-datasheet |
| control_freq_hz | 1000 (host control loop; torque loop inside motor closed at 5 kHz; joint position sampled at 1000 Hz) | shadow-2021-datasheet; shadow-2026-productpage |
| comms | EtherCAT | shadow-2021-datasheet |
| tactile_present | optional (PST fitted "as standard" per 2021 datasheet, but framed as a fitted option/SKU choice on current product page; BioTac and STF are explicit paid options) | shadow-2021-datasheet; shadow-2026-productpage |
| tactile_type | force-torque-only (standard PST); BioTac option adds multimodal (force, vibration, temperature) sensing — not counted here as standard | shadow-2021-datasheet |
| tactile_coverage | fingertip | shadow-2021-datasheet |
| tactile_taxels | unclear (PST is a single-region sensor per fingertip, not a taxel array; no channel count published) | shadow-2021-datasheet |
| price_usd | unclear (quote-only; third-party marketplace pages cite ~$100k-$150k but these are not vendor-confirmed quotes, so left unclear per the "quote-only vendors get unclear" rule) | shadow-2021-datasheet |
| price_year | unclear | n/a |
| open_cad_bom | no (source code/schematics available only under NDA on request; not public) | shadow-2021-datasheet |
| sim_model_mjcf | TBD-local | n/a |
| sim_model_urdf | TBD-local | n/a |
| menagerie_dir | TBD-local | n/a |
| primary_citation | shadow-2021-datasheet | — |

## Sources
- `shadow-2021-datasheet` — Shadow Robot Company, "Shadow Dexterous Hand Technical Specification," Release: February 2021 (PDF, © 2022). Type: datasheet. URL: https://www.shadowrobot.com/wp-content/uploads/2022/03/shadow_dexterous_hand_e_technical_specification.pdf . Verified: yes (fetched and parsed full PDF text).
- `shadow-2026-productpage` — Shadow Robot Company, "Shadow Dexterous Hand Series." Type: product-page. URL: https://shadowrobot.com/dexterous-hand-series/ . Verified: yes.
- `wikipedia-2026-shadowhand` — Wikipedia, "Shadow Hand." Type: survey (tertiary/independent cross-check, not one of the 7 competing surveys). URL: https://en.wikipedia.org/wiki/Shadow_Hand . Verified: yes.
- `lin-2025-iopreview` — "A comprehensive review of dexterous robotic hands: design, implementation, and evaluation," Bioinspir. Biomim., 2025 (competing survey #2). Type: survey. URL: https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1 . Verified: yes (fetched; contains a comparison Table 7 with Shadow Motor Hand specs).
- `andrychowicz-2018-inhand` — Andrychowicz et al., "Learning Dexterous In-Hand Manipulation," arXiv:1808.00177 (published version: Int. J. Robotics Research 2020). Type: individual-paper. URL: https://arxiv.org/abs/1808.00177 (fetched via https://ar5iv.labs.arxiv.org/html/1808.00177). Verified: yes.
- `openai-2019-rubiks` — OpenAI et al. (Akkaya, Andrychowicz, ... Zaremba), "Solving Rubik's Cube with a Robot Hand," arXiv:1910.07113, 2019. Type: individual-paper. URL: https://arxiv.org/abs/1910.07113 (fetched via https://ar5iv.labs.arxiv.org/html/1910.07113). Verified: yes.
- `openai-2022-bimanual` — attempted lookup for "Towards Human-Level Bimanual Dexterous Manipulation with Reinforcement Learning," arXiv:2206.08686. Type: individual-paper. URL: https://arxiv.org/abs/2206.08686. Verified: yes (fetched), but the fetch did not confirm which physical hand (if any real hardware) was used — appears to be an Isaac-Gym simulation-only benchmark (Bi-DexHands); NOT used to support any field above pending confirmation of hand identity. Flagged, not cited into spec_source_keys.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | "Learning Dexterous In-Hand Manipulation" — block/octagonal-prism in-hand reorientation, trained via PPO in MuJoCo with domain randomization, transferred to the physical Shadow Hand; policy runs at ~12 Hz high-level / ~1 kHz low-level joint PD | andrychowicz-2018-inhand | individual-paper |
| RL-sim2real | "Solving Rubik's Cube with a Robot Hand" — Automatic Domain Randomization (ADR) + PPO, MuJoCo physics + ORRB/Unity3D rendering, sim-to-real transfer to a modified Shadow E3M5R hand; PhaseSpace motion capture for fingertip tracking, 3 Basler RGB cameras for cube-face pose; command frequency 12.5 Hz. 60% success on a 15-rotation scramble, 20% on a maximally-difficult (26-rotation) scramble | openai-2019-rubiks | individual-paper |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "in-hand manipulation" — reorienting a block or octagonal prism to a target orientation while held in-hand, tracked via motion capture + RGB cameras | in-hand-reorientation | andrychowicz-2018-inhand |
| "solve a Rubik's cube" — face rotations and cube reorientation ("flips") to reach a solved state per Kociemba's algorithm | in-hand-reorientation | openai-2019-rubiks |

## Conflicts noted
- **n_dof / n_doa convention.** The Shadow-published datasheet and product page, Wikipedia, and both OpenAI papers (`andrychowicz-2018-inhand`, `openai-2019-rubiks`) consistently report **24 kinematic DoF / joints, actuated by 20 tendon-driven motors** (n_dof=24, n_doa=20 — the classic "24 joints, 20 actuators" framing, with distal-joint coupling and underactuation in the fingers). By contrast, `lin-2025-iopreview` (competing survey #2, Table 7) reports the "Shadow Motor Hand" as **DoF=20, Actuated DoF=20**. **Corrected 2026-08-06:** an earlier version of this note said the survey "folds the coupled joints out of its DoF count entirely," implying concealment. That was checked against the publisher page and is wrong. Table 7 carries a *separate joints column reading 24*, and the survey's body text states the hand "contains 24 joints" whose DIP and PIP joints "are coupled, resulting in 20 DoF." The survey is explicit and internally consistent — it simply defines DoF as independent freedoms after coupling, where the vendor and the OpenAI papers define it as joint count before coupling. Both values are recorded here; the stub uses the datasheet convention (n_dof=24, n_doa=20) as primary since it is the originating source. The transferable finding is that **"DoF" carries two incompatible definitions across this literature and most sources never state which they use** — see the headline section of `../hardware-comparison.md`.
- **Tactile sensor naming/count.** The 2021 vendor datasheet calls the standard fingertip sensor a "Pressure Sensor Tactile (PST)," singular per fingertip, "fitted as standard." The current (2026) product page instead calls the standard sensor a "Shadow Tactile Fingertip (STF)" and frames it as "2 fitted standard, up to 5 maximum" (i.e., a per-fingertip optional upgrade count), suggesting either a product-line renaming or a genuine hardware revision between the 2021 spec sheet and the current line. Not resolved — recorded as-is.
- **Price.** No vendor-quoted figure found (quote-only). Third-party marketplace/blog pages (not fetched/verified as authoritative and therefore NOT used as a source key) cite figures around $100,000-$150,000; left as `unclear` per the project rule against estimating quote-only prices.
