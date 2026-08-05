---
hand_name: Wuji Hand 2
manufacturer: Wuji Technology (Wuji Tech; parent company Pan-Motor / Pan Motor)
year_introduced: 2026
hand_class: fully-actuated-rigid
n_dof: 20
n_doa: 20
n_fingers: 5
actuation: BLDC-direct
backdrivable: yes
joint_torque_sensing: unclear
fingertip_force_n: 15
payload_kg: unclear
mass_g: 745
repeatability_mm: unclear
control_freq_hz: 1000
comms: Ethernet (100BASE-TX per official docs/reseller pages; 1000BASE-T per one reseller page — see Conflicts)
tactile_present: yes
tactile_type: force-torque-only
tactile_coverage: fingertip
tactile_taxels: unclear
price_usd: 19500
price_year: 2026
open_cad_bom: partial
sim_model_mjcf: yes
sim_model_urdf: yes
menagerie_dir: none
primary_citation: wuji-2026-hand2-productpage
spec_source_keys: wuji-2026-hand2-productpage;wuji-2026-docs-overview;usrobotstore-2026-wujihand2;aifitlab-2026-wujihand2;wuji-technology-2026-github-description;revolutioninai-2026-wujihand;humanoidsdaily-2025-wujihand
notes: |
  Identity confirmed: the product is "Wuji Hand 2," made by Wuji Technology / Wuji Tech (also
  styled WUJI TECH; 无际科技 could not be independently confirmed as the Chinese-script company
  name via search — Chinese-language search for "无际科技 灵巧手" returned no hits for this
  company, only unrelated dexterous-hand players (Lingxin Qiaohand, OYMotion). The official
  site is wuji.tech and documentation is at docs.wuji.tech, both English-primary; no Chinese-
  script company name was located in this pass, so the CJK name in the task prompt is unverified
  and omitted from `manufacturer` rather than guessed.
  Wuji Tech's *first-generation* "Wuji Hand" launched September 2025 (~$5,000 street price per
  one source, mass <600 g, 201x75x50 mm). "Wuji Hand 2" is a distinct, newer 20-DoF product that
  made its public debut at ICRA 2026 (June 2-4, Booth #121); official docs describe the current
  hardware as a "Beta 1" release whose "parameters and behavior don't represent the final
  product" — so some fields (payload, repeatability, joint-level torque sensing, exact taxel
  count) are not published for Hand 2 specifically even though analogous Gen-1 numbers circulate
  in press coverage. Those Gen-1 numbers (10 kg static grasp payload, ±1 mm repeatability) are
  NOT carried over into this stub's fields — recorded only under Conflicts/notes to avoid
  conflating generations, per the no-silent-inference rule.
  fingertip_force_n = 15 N is sourced from AIFITLAB's Wuji Hand 2 product page ("≥ 15 N peak
  force capacity"), which is Hand-2-specific; this happens to match the figure widely quoted for
  Gen 1, which is itself a mild reassurance but also a risk of press conflation — flagged.
  joint_torque_sensing is distinct from the "multi-axis force/torque fingertip sensing" that is
  documented — no source states joint-level torque sensing, so this field is `unclear` rather
  than inferred from the fingertip F/T sensor.
  tactile_taxels is `unclear` because the described sensing is a discrete multi-axis F/T sensor
  per fingertip, not a taxel array with a channel count; no source gives a taxel/channel number
  for Wuji Hand 2 (contrast with vision-based tactile skins that publish taxel counts).
  price_usd = $19,500 is corroborated identically by two independent reseller/integrator
  storefronts (US Robot Store, AIFITLAB) as of the August 2026 access date; this is a reseller
  list price, not confirmed as Wuji Technology's own factory-direct price, and Wuji's own
  wuji.tech/en/hand2 page does not list a price at all — flagged, not treated as a manufacturer
  price.
  open_cad_bom = partial: the wuji-technology/wuji-description GitHub repo is MIT-licensed and
  publishes STEP CAD for the hand frame, adapters, and full Hand-2-Beta1 assemblies, plus a
  full bill of materials for an open-source RL (reinforcement-learning) mounting base — but no
  complete bill of materials for the hand itself was found, so this is "partial," not "yes."
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | Wuji Hand 2 | wuji-2026-hand2-productpage |
| manufacturer | Wuji Technology (Wuji Tech; parent Pan-Motor) | revolutioninai-2026-wujihand |
| year_introduced | 2026 (ICRA 2026 public debut, June 2-4); distinct from Gen-1 "Wuji Hand" launched Sept 2025 | revolutioninai-2026-wujihand |
| hand_class | fully-actuated-rigid (20 actuated revolute joints, direct-drive, no stated underactuation) | wuji-technology-2026-github-description |
| n_dof | 20 (5 fingers x 4 joints, each independently actuated) | wuji-2026-docs-overview; wuji-technology-2026-github-description |
| n_doa | 20 ("20 actuated revolute joints" — DoF and DoA equal, no coupling stated) | wuji-technology-2026-github-description |
| n_fingers | 5 | wuji-2026-docs-overview; usrobotstore-2026-wujihand2 |
| actuation | BLDC-direct ("back-drivable direct-drive rotary joints" with FOC/field-oriented vector control) | wuji-2026-docs-overview; usrobotstore-2026-wujihand2 |
| backdrivable | yes (explicitly stated "back-drivable direct-drive rotary joints" on both official docs and reseller pages) | wuji-2026-docs-overview; usrobotstore-2026-wujihand2 |
| fingertip_force_n | 15 ("≥ 15 N peak force capacity") | aifitlab-2026-wujihand2 |
| mass_g | 745 (745 ± 10 g, excluding cables) | wuji-2026-docs-overview; usrobotstore-2026-wujihand2 |
| control_freq_hz | 1000 (1000 Hz across 20 axes) | wuji-2026-hand2-productpage; wuji-2026-docs-overview; usrobotstore-2026-wujihand2 |
| comms | Ethernet, 100BASE-TX (official docs, usrobotstore) vs 1000BASE-T (aifitlab) — see Conflicts | wuji-2026-hand2-productpage; wuji-2026-docs-overview; aifitlab-2026-wujihand2 |
| tactile_present | yes (multi-axis force/torque fingertip sensing) | wuji-2026-hand2-productpage; aifitlab-2026-wujihand2 |
| tactile_type | force-torque-only (discrete multi-axis F/T sensor per fingertip; no vision/resistive/capacitive array described) | wuji-2026-hand2-productpage; aifitlab-2026-wujihand2 |
| tactile_coverage | fingertip | wuji-2026-hand2-productpage; aifitlab-2026-wujihand2 |
| price_usd | 19500 (identical figure at two independent reseller storefronts) | usrobotstore-2026-wujihand2; aifitlab-2026-wujihand2 |
| price_year | 2026 (access/listing date; not stated as a fixed vendor list price on wuji.tech itself) | usrobotstore-2026-wujihand2; aifitlab-2026-wujihand2 |
| open_cad_bom | partial (STEP CAD for hand assemblies public under MIT license; full BOM published only for an open-source mounting base, not the hand itself) | wuji-technology-2026-github-description |
| sim_model_mjcf | yes (MJCF assets in `wuji-technology/wuji-description`, plus a dedicated `wuji-technology/mujoco-sim` demo repo) | wuji-technology-2026-github-description |
| sim_model_urdf | yes (URDF assets, relative-path and `package://` variants, in `wuji-technology/wuji-description`) | wuji-technology-2026-github-description |
| notes | see above | — |

## Sources
- `wuji-2026-hand2-productpage` — Wuji Technology, "Wuji Hand 2" product page. Type: product-page. URL: https://wuji.tech/en/hand2. Verified: yes (fetched successfully).
- `wuji-2026-docs-overview` — Wuji Technology, "Product Introduction," Docs Center, Wuji Hand latest overview. Type: datasheet. URL: https://docs.wuji.tech/docs/en/wuji-hand/latest/overview/. Verified: yes (fetched successfully; page self-identifies content as "Beta1 product specifications").
- `usrobotstore-2026-wujihand2` — US Robot Store, "Wuji Hand 2 | 20-DoF Dexterous Robotic Hand for Humanoid Robots" (reseller/integrator product page). Type: product-page. URL: https://www.usrobotstore.com/products/wuji-hand-2-20-dof-dexterous-robotic-hand-for-humanoid-robots. Verified: yes (fetched successfully).
- `aifitlab-2026-wujihand2` — AIFITLAB, "WUJI HAND 2" (reseller/integrator product page). Type: product-page. URL: https://aifitlab.com/products/wuji-hand-2. Verified: yes (fetched successfully).
- `wuji-technology-2026-github-description` — Wuji Technology, `wuji-description` GitHub repository (MIT-licensed URDF/MJCF/USD/STEP assets for Wuji Hand 2 Beta 1). Type: datasheet (source assets). URL: https://github.com/wuji-technology/wuji-description. Verified: yes (fetched successfully). Related but not separately cited: `wuji-technology/mujoco-sim` and `wuji-technology/isaaclab-sim` demo repos, and `wuji-technology/wuji-hand-description` (an older/renamed repo surfaced by search but not fetched directly — Verified: no, not used for any field value).
- `revolutioninai-2026-wujihand` — Revolution in AI (blog), "The Wuji Hand Is a $5,000 Robot Hand That Exposes Humanoid Robotics' Real Problem" (2026-07). Type: product-page (press/blog). URL: https://www.revolutioninai.com/2026/07/wuji-hand-robot-direct-drive-humanoid.html. Verified: yes (fetched successfully), but the article itself explicitly cautions that "no independent third-party testing of the Wuji Hand 2 has been published" and its specs derive from company claims at ICRA 2026 — used here only for manufacturer/parent-company framing and the ICRA 2026 debut date, not for any numeric hand-2-specific spec.
- `humanoidsdaily-2025-wujihand` — Humanoids Daily, "Wuji Tech Reveals High-Dexterity Robotic Hand for Humanoid Applications." Type: product-page (press/trade coverage). URL: https://www.humanoidsdaily.com/news/wuji-tech-reveals-high-dexterity-robotic-hand-for-humanoid-applications. Verified: yes (fetched successfully), but this article's specs (580 g mass, 201x75x50 mm, USB/RS-485/EtherCAT comms, 10 kg static grasp, ±1 mm repeatability) describe the *original Gen-1 Wuji Hand* (launched Sept 2025), not Wuji Hand 2 — used only to establish the Gen-1/Gen-2 distinction, not as a Hand-2 source for any field above.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| RL-sim2real | A GitHub repository, `wuji-technology/wuji-mjlab`, is titled "Wuji Hand in-hand reorientation RL with sim-to-real deployment, built on mjlab" — repo exists and its title asserts RL-sim2real work on in-hand reorientation, but the repo's contents/results were not fetched or verified in this pass. | wuji-technology-2026-mjlab-github (not in spec_source_keys; found via search snippet only, Verified: no) | Wuji Technology (self-reported, unverified in depth) |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "in-hand reorientation" (per the `wuji-mjlab` repo title only; not independently confirmed with results/videos in this pass) | in-hand-reorientation | wuji-technology-2026-mjlab-github (Verified: no) |
| unclear — no other task-level evaluation (grasping trial sets, tool-use benchmarks, etc.) found in vendor/reseller/press material for Wuji Hand 2 beyond generic "biomimetic," "high-dynamic manipulation," and teleoperation-demo marketing language | — | — |

## Conflicts noted
- **Mass**: 745 ± 10 g (Wuji's own docs.wuji.tech and the usrobotstore reseller page, both fetched directly) vs "around 0.5 kg" for "Gen 2" per `revolutioninai-2026-wujihand`, a secondary blog source that itself flags its specs as unverified company claims. Treated 745 g as the value of record; the ~0.5 kg figure is recorded here rather than silently discarded.
- **Operating voltage**: 12 V DC (official docs.wuji.tech and usrobotstore) vs 16–58 V DC (aifitlab). Not resolved; not a spec-sheet column in this schema but noted because it co-occurs with the comms conflict below and suggests the reseller page may describe a different power/interface variant or simply contain an error.
- **Communication interface**: Ethernet 100BASE-TX (docs.wuji.tech, usrobotstore) vs Ethernet 1000BASE-T (aifitlab). Both `wuji-2026-docs-overview`/`usrobotstore-2026-wujihand2` vs `aifitlab-2026-wujihand2`. Recorded in `comms` field rather than silently picking one.
- **Generation conflation risk (payload, repeatability)**: Press/search-summary material states a 10 kg static full-hand grasp payload and ±1 mm positioning repeatability for the *original Wuji Hand* (Gen 1) — per `humanoidsdaily-2025-wujihand` and other search-only hits (e.g., a `sudoremove.com` page and a `roboticscenter.ai` blog, neither fetched directly, Verified: no). No source found stating these figures specifically for Wuji Hand 2. Rather than carry the Gen-1 numbers into the Hand-2 row, `payload_kg` and `repeatability_mm` are recorded as `unclear` for this stub.
- **Fingertip force generational overlap**: `fingertip_force_n = 15` is sourced from AIFITLAB's Wuji Hand 2 page ("≥ 15 N"), but the identical "~15 N" figure is also the widely repeated Gen-1 number (`revolutioninai-2026-wujihand`, `humanoidsdaily-2025-wujihand`). Possible that resellers copy-pasted the Gen-1 figure into the Gen-2 listing rather than an independently measured Gen-2 value; flagged as a risk rather than presented as fully independent corroboration.
- **DoF vs DoA naming convention**: All sources describe Wuji Hand 2 as having 20 "active"/"actuated" degrees of freedom with no mention of any unactuated/coupled joint, so `n_dof` and `n_doa` are recorded as equal (20/20) per the joints-before-coupling / independent-actuators convention in this directory's README — no disagreement found between sources on this point for Hand 2.
- **Company Chinese-script name**: The task brief referenced "无际科技" as a possible Chinese name; a targeted Chinese-language search for "无际科技 灵巧手" returned no results identifying this as Wuji Technology's registered Chinese name (results instead surfaced unrelated companies, e.g. Lingxin Qiaohand, OYMotion/傲意科技). No English-language source fetched in this pass stated a Chinese-script legal name either. Left unresolved / unconfirmed rather than assumed.
