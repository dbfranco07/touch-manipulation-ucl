---
hand_name: AGILINK OmniHand 3 Ultra-T
manufacturer: AGILINK (spin-off of AGIBOT, Shanghai; independent entity since January 2026)
year_introduced: 2026
hand_class: tendon-driven
availability: research-product
n_dof: 22
n_doa: 22
n_fingers: unclear
actuation: tendon-remote
backdrivable: unclear
joint_torque_sensing: unclear
fingertip_force_n: unclear
payload_kg: 5
mass_g: 500
repeatability_mm: unclear
control_freq_hz: unclear
comms: CANFD/EtherCAT
tactile_present: yes
tactile_type: unclear
tactile_coverage: full-hand
tactile_taxels: unclear
price_usd: unclear
price_year: unclear
open_cad_bom: no
sim_model_mjcf: no
sim_model_urdf: no
menagerie_dir: none
primary_citation: agilink-2026-ultra-t-product-page
spec_source_keys: agilink-2026-ultra-t-product-page;agilink-2026-ultra-m-product-page;agilink-2026-about;agilink-2026-homepage;humanoidsdaily-2026-agilink-unicorn;humanoidsdaily-2026-agilink-ultra-m-contact;pandaily-2026-agilink-launch;store-agibot-2026-dexterous-hand;github-agibottech-2026-omnihand-sdk;robotsinternational-2026-omnihand-pro;spectrum-2026-agilink-contact;robotsasia-2026-omnihand-series
notes: |
  Naming/branding: the task brief's working names ("OmniHand 3 Ultra-T", "AgiBot",
  "Agilink"/"AgiLink", "Zhiyuan"/智元机器人) map onto a real, confirmed product line, but the
  vendor identity has a wrinkle. AGIBOT (Zhiyuan Robotics, 智元机器人, Shanghai) originally
  developed the OmniHand line in-house (sold today as "OmniHand 2025" / "OmniHand Pro 2025"
  via store.agibot.com). In August 2023 this became an internal dexterous-hand division;
  in January 2026 that division spun out as an independent company, AGILINK (styled
  "AGILINK", not "AgiLink"), which became a unicorn in mid-2026 (agilink-2026-about;
  humanoidsdaily-2026-agilink-unicorn). AGILINK's own site (agilink-ai.com) is the
  authoritative source for the OmniHand 3 generation. Some press still refers to the
  Ultra-T loosely as "AGIBOT's OmniHand 3 Ultra-T" reflecting the incomplete brand
  separation — recorded as a conflict below, not resolved.
  SKU disambiguation: the OmniHand 3 generation (announced/launched April 2026 at AGIBOT's
  Partner Conference, APC 2026) is a family, not one product: OmniHand 3 Lite (compact,
  4-DOF per the SDK repo, CAN comms), OmniHand 3 Ultra-M (flagship, direct-drive, 20 active
  DOF, 630 g, vision-based tactile, debuted at ICRA 2026 Vienna), and OmniHand 3 Ultra-T
  (flagship, tendon-driven, 22 active DOF + a separately-counted 3-DOF wrist, <500 g hand
  mass). Per the task instructions this file describes ONLY the Ultra-T SKU; Ultra-M and
  Lite numbers appear only in the Field provenance / Conflicts sections for contrast and
  must not be blended into the Ultra-T row above.
  Tactile modality left `unclear` rather than assumed: the Ultra-T vendor page describes
  "full-hand distributed 3D tactile sensing" at 0.01 N resolution plus a separate in-palm
  camera, but never states whether the tactile skin itself is vision-based (as explicitly
  confirmed for the sibling Ultra-M, which uses per-fingertip vision-based tactile modules),
  piezoresistive (as used on the older non-Ultra OmniHand/OmniHand Pro 2025 SKUs), or some
  other transduction. Rather than infer from family resemblance, this is recorded as
  `unclear`.
  n_fingers left `unclear`: multiple reseller pages describe the general AGIBOT/AGILINK
  OmniHand series as "anthropomorphic five-finger" hands, but no source found explicitly
  states finger count for the Ultra-T SKU specifically, and the reseller pages describing
  "five-finger" were only reachable via WebSearch snippets (WebFetch of the underlying
  reseller page was not attempted/verified), so this alone cannot solely support a numeric
  cell per the sourcing rule.
  Price: no price was found anywhere for Ultra-T. store.agibot.com and robotsasia.com list
  concrete USD prices for OmniHand 2025 ($4,420), OmniHand 2025 w/ Tactile ($5,360), and
  OmniHand Pro 2025 ($14,610), and list OmniHand 3 Lite as "Add to Quote" — but neither
  Ultra-T nor Ultra-M appear in either store listing at all, consistent with these being
  very recently launched, direct-sale/quote-only flagship SKUs not yet in the standard
  storefront. No CNY figure was found either, so no conversion was attempted.
  No public CAD/BOM/MJCF/URDF was found for Ultra-T specifically. The one public AGILINK
  SDK repo (github.com/AgibotTech/agillink_omnihand_sdk) documents kinematics/control APIs
  for OmniHand 2025 (O10), OmniHand Pro 2025 (O12), OmniHand 3 Lite (H3L), and a UMI
  teleoperation variant (O10 UMI) — it does not list Ultra-T or Ultra-M among supported
  models, and no MuJoCo or URDF assets were found in it at all.
---

## Field provenance
| field | value | source key |
|---|---|---|
| hand_name | AGILINK OmniHand 3 Ultra-T | agilink-2026-ultra-t-product-page |
| manufacturer | AGILINK, spin-off of AGIBOT (independent since Jan 2026) | agilink-2026-about; humanoidsdaily-2026-agilink-unicorn |
| year_introduced | 2026 (Omni 3 series launched/unveiled at APC 2026, April 17-18 2026) | agilink-2026-about; humanoidsdaily-2026-agilink-unicorn |
| hand_class | tendon-driven (vendor page title: "Tendon-driven Flagship Hand") | agilink-2026-ultra-t-product-page; agilink-2026-homepage |
| availability | research-product (sold/quoted as a standalone end-effector via the AGIBOT/AGILINK OmniHand storefront family; also deployed on AGIBOT humanoid platforms per company materials — both framings coexist, see notes) | store-agibot-2026-dexterous-hand; agilink-2026-about |
| n_dof | 22 (finger DOF only; described as "22 active degrees of freedom plus a 3-DoF wrist" — the +3 wrist DOF is excluded here as wrist, not hand, consistent with hand-only scoping) | agilink-2026-ultra-t-product-page; humanoidsdaily-2026-agilink-unicorn |
| n_doa | 22 (same "active degrees of freedom" language as n_dof; no source states a joint-count-vs-motor-count split, so DoF and DoA are recorded equal rather than inferring underactuation) | agilink-2026-ultra-t-product-page; humanoidsdaily-2026-agilink-unicorn |
| n_fingers | unclear (no source found explicitly states finger count for this SKU; see notes) | — |
| actuation | tendon-remote ("tendon-driven" stated on vendor page and homepage nav) | agilink-2026-ultra-t-product-page; agilink-2026-homepage |
| backdrivable | unclear (not stated for Ultra-T) | — |
| joint_torque_sensing | unclear (page describes tactile force resolution, not joint-level torque sensing) | — |
| fingertip_force_n | unclear (no fingertip-force figure published for Ultra-T; Ultra-M's 0-30N range is a different SKU) | — |
| payload_kg | 5 | humanoidsdaily-2026-agilink-unicorn |
| mass_g | 500 ("weighs under 500 grams" / hand mass; vendor page separately gives a "full assembly weight" of ~1.7kg which is not used here as it likely includes forearm/actuation pack) | agilink-2026-ultra-t-product-page; humanoidsdaily-2026-agilink-unicorn; pandaily-2026-agilink-launch |
| repeatability_mm | unclear | — |
| control_freq_hz | unclear | — |
| comms | CANFD/EtherCAT | agilink-2026-ultra-t-product-page |
| tactile_present | yes ("full-hand distributed 3D tactile sensing... 0.01N resolution and in-palm camera") | agilink-2026-ultra-t-product-page |
| tactile_type | unclear (transduction mechanism not stated for Ultra-T; see notes) | — |
| tactile_coverage | full-hand | agilink-2026-ultra-t-product-page |
| tactile_taxels | unclear (no taxel/channel count published for Ultra-T; Ultra-M's ~50,000 points/cm² figure is a different SKU) | — |
| price_usd | unclear (not listed anywhere; see notes) | — |
| price_year | unclear (no price_usd to attach a year to) | — |
| open_cad_bom | no (no CAD or BOM found publicly for Ultra-T) | github-agibottech-2026-omnihand-sdk |
| sim_model_mjcf | no | github-agibottech-2026-omnihand-sdk |
| sim_model_urdf | no (SDK repo documents O10/O12/H3L/O10-UMI models only, not Ultra-T) | github-agibottech-2026-omnihand-sdk |
| menagerie_dir | none (confirmed against local `mujoco_menagerie/` checkout — no matching directory) | — |

## Sources
- `agilink-2026-ultra-t-product-page` — AGILINK, "OmniHand 3 Ultra-T" product page. Type: product-page. URL: https://www.agilink-ai.com/omni-hand3-ultra-t.html. Verified: yes (fetched successfully).
- `agilink-2026-ultra-m-product-page` — AGILINK, "OmniHand Ultra-M — Flagship direct-driven dexterous hand" product page. Type: product-page. URL: https://www.agilink-ai.com/ultra-m.html. Verified: yes (fetched successfully; used only for sibling-SKU contrast, not for any Ultra-T cell).
- `agilink-2026-about` — AGILINK, "About AGILINK | Make Dexterity Real." Type: product-page (company/about page). URL: https://www.agilink-ai.com/about.html. Verified: yes (fetched successfully).
- `agilink-2026-homepage` — AGILINK, company homepage / product navigation. Type: product-page. URL: https://www.agilink-ai.com/. Verified: yes (fetched successfully).
- `humanoidsdaily-2026-agilink-unicorn` — Humanoids Daily, "AGILINK Hits Unicorn Status: AGIBOT's Dexterous Hand Spin-off Raises Hundreds of Millions." Type: individual-paper (trade press). URL: https://www.humanoidsdaily.com/news/agilink-hits-unicorn-status-agibot-s-dexterous-hand-spin-off-raises-hundreds-of-millions. Verified: yes (fetched successfully).
- `humanoidsdaily-2026-agilink-ultra-m-contact` — Humanoids Daily, "The Contact Problem: How AGILINK's New OmniHand 3 Ultra-M is Teaching Robots to Feel." Type: individual-paper (trade press). URL: https://www.humanoidsdaily.com/news/the-contact-problem-how-agilink-s-new-omnihand-3-ultra-m-is-teaching-robots-to-feel. Verified: yes (fetched successfully). Primarily about Ultra-M; the one Ultra-T-specific line used here ("autonomous in-hand ball rotation demonstrated") is drawn from this same fetch.
- `pandaily-2026-agilink-launch` — Pandaily, "AGILINK Launches OmniHand 3 Series, Ships Over 8,000 Dexterous Hands." Type: product-page (trade press). URL: https://pandaily.com/agilink-launches-omni-hand-3-series-ships-over-8-000-dexterous-hands. Verified: no (WebFetch returned only the page headline, likely paywalled/JS-gated; figures attributed to it elsewhere on the web came through WebSearch's own snippet synthesis, not a successful fetch of this tool). Not used to solely support any numeric cell.
- `store-agibot-2026-dexterous-hand` — AGIBOT, official storefront, "Dexterous Hand" collection. Type: product-page. URL: https://store.agibot.com/collections/dexterous-hand. Verified: yes (fetched successfully). Confirms OmniHand 2025 / OmniHand 2025 w/ Tactile / OmniHand Pro 2025 pricing; confirms Ultra-T/Ultra-M are NOT listed in this store.
- `github-agibottech-2026-omnihand-sdk` — AgibotTech, `agillink_omnihand_sdk` GitHub repository. Type: datasheet (SDK/API docs). URL: https://github.com/AgibotTech/agillink_omnihand_sdk. Verified: yes (fetched successfully).
- `robotsinternational-2026-omnihand-pro` — Robots International, "Agibot Omnihand Pro 2025 Anthropomorphic Five-Finger Dexterous Robot Hand: Specs, Uses & FAQ." Type: product-page (reseller). URL: https://www.robotsinternational.com/Agibot-Omnihand-Pro-2025.htm. Verified: no (only seen via WebSearch snippet/synthesis; page itself not fetched by this tool). Used only as corroborating context that the OmniHand family generally is five-finger/anthropomorphic — explicitly NOT used to support the `n_fingers` cell for Ultra-T, which is marked `unclear`.
- `spectrum-2026-agilink-contact` — IEEE Spectrum, "Beyond Dexterity: Why Contact May Define the Next Era of Robotics." Type: individual-paper (tech press). URL: https://spectrum.ieee.org/agilink-contact-intelligence-robot-manipulation. Verified: yes (fetched successfully). Describes Ultra-M's learning pipeline and tasks (balloon animal, feather handling); does not describe Ultra-T.
- `robotsasia-2026-omnihand-series` — Robots Asia, "AgiBot OmniHand Asia | Dexterous Robot Hand Full Guide." Type: product-page (reseller). URL: https://www.robotsasia.com/AgiBot-OmniHand-Series.htm. Verified: yes (fetched successfully). Confirms no Ultra-T/Ultra-M listing/pricing present.

## Learning methods
| method_family | paper / evidence | source key | attribution |
|---|---|---|---|
| unclear | No individual-paper or press evidence found tying a specific learning method (RL, imitation, teleop, VLA) to the Ultra-T SKU specifically. IEEE Spectrum's account of a hybrid imitation + RL-from-human-intervention pipeline (balloon-animal folding, feather handling) is explicitly about the sibling Ultra-M (direct-drive), not Ultra-T. | spectrum-2026-agilink-contact | different SKU — not applicable to Ultra-T |

## Tasks
| raw task phrase (as the paper words it) | task_category | source key |
|---|---|---|
| "autonomous in-hand ball rotation demonstrated" | in-hand-reorientation | humanoidsdaily-2026-agilink-ultra-m-contact |
| balloon-animal folding / feather handling (for contrast: these are Ultra-M tasks, not Ultra-T) | deformable | spectrum-2026-agilink-contact |

## Conflicts noted
- **Vendor identity / naming**: AGILINK describes itself as an independent company, spun out from AGIBOT in January 2026 (`agilink-2026-about`), but multiple press pieces and reseller sites still describe the OmniHand line, including the 3-series, as "AGIBOT's" products, and the storefront for the older OmniHand 2025/Pro 2025 SKUs remains at `store.agibot.com` rather than an AGILINK domain. Not resolved — recorded as an unsettled brand-separation state as of this research pass (Aug 2026).
- **DoF/DoA convention and wrist scoping**: `agilink-2026-ultra-t-product-page` and `humanoidsdaily-2026-agilink-unicorn` both phrase the spec as "22 active degrees of freedom plus a 3-DoF wrist." This file records `n_dof`/`n_doa` as 22 (hand only, wrist excluded), matching the convention used elsewhere in this dataset (e.g. Sharpa Wave), but a reader counting hand+wrist together would get 25 — flagged so the two conventions aren't silently conflated. Separately, an earlier WebSearch-synthesized (not directly fetched) summary paraphrased the same fact as ">25 degrees of freedom" — consistent with 22+3, not a real conflict, but noted since it came from a different, weaker source path (pandaily-2026-agilink-launch, Verified: no).
- **Tactile modality across sibling SKUs**: Ultra-M is explicitly and repeatedly described as vision-based tactile sensing per fingertip (`agilink-2026-ultra-m-product-page`, `humanoidsdaily-2026-agilink-ultra-m-contact`, `spectrum-2026-agilink-contact`). Ultra-T's tactile modality is not explicitly named in any source found (only "3D tactile sensing" + a separate in-palm camera) — recorded as `unclear` for Ultra-T rather than assumed to match Ultra-M by family resemblance.
- **Mass**: vendor page distinguishes a ~500 g hand-only mass from a ~1.7 kg "full assembly" mass; this file uses the 500 g hand-only figure per the schema's "hand only, excluding arm/external actuator packs" convention. Not a disagreement between sources, but a same-source internal distinction worth flagging since the two numbers could easily be confused.
- **Payload figures across sibling SKUs**: Ultra-T is reported at 5 kg payload (`humanoidsdaily-2026-agilink-unicorn`), while Ultra-M is reported at 3 kg stable-grasp / 8 kg lifting capacity (`agilink-2026-ultra-m-product-page`) — different SKUs, not a genuine conflict, but noted to prevent the numbers being cross-attributed.
- **Availability classification**: could plausibly be coded `humanoid-integrated` instead of `research-product`, since AGIBOT/AGILINK also integrate OmniHand-family hands onto their own humanoid platforms. Coded here as `research-product` because Ultra-T is marketed and (for sibling SKUs) sold as a standalone end-effector product; the two framings are not mutually exclusive and are not resolved further.
