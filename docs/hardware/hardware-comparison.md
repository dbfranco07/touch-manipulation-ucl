# Hardware comparison: dexterous hands

Rendered spec tables for the 25 hands in `hands.csv`, split into four themed tables (30
columns will not fit one readable table), followed by coverage statistics and a
consolidated conflicts record. All values are keyed by `hand_name` and traceable to
`sources.md` via `spec_source_keys` in `hands.csv` -- see that file for full provenance,
and the per-hand `_raw/<slug>.md` stub for the field-by-field derivation. Unfamiliar
terms are defined in `glossary.md`.

`unclear` is a finding, not a gap (see `README.md`). A `[conflict]` suffix on a value
means multiple sources disagree and both figures are spelled out in that hand's `notes`
cell in `hands.csv`.

**Verification status.** These tables were assembled by research agents and then audited.
The audit changed three things, all recorded in place rather than quietly patched:

1. The "headline finding" about the IOP survey collapsing Shadow's underactuation was
   **wrong** and is corrected in the Conflicts section below. The corrected version is a
   more useful finding than the original.
2. Citation key `park-2025-iopreview` asserted a first-author surname that does not exist
   on the paper; the actual first author is **Lin** (Yu-Ying Lin, Ritik Raj, Jia-Yang
   Juang). Renamed to `lin-2025-iopreview` throughout.
3. Citation key `andrychowicz-2019-hindsight` had both a wrong year (arXiv:1808.00177 is
   2018) and a wrong keyword ("hindsight" belongs to an unrelated paper). Renamed to
   `andrychowicz-2018-inhand`.

**Expanded 2026-08-06 from 15 to 25 hands.** Ten hands were added to correct a recency
skew: the original set stopped at 2024-era research hardware plus one 2025 commercial
hand, which is also where the competing surveys stop. The additions are three
humanoid-integrated hands (Tesla Optimus Gen 3, Figure 03, 1X NEO), five recent
commercial hands (Wuji Hand 2, AGILINK OmniHand 3 Ultra-T, Linker Hand L20, Unitree
Dex5-1, Robot Era XHand1), and two vendor-lineage additions (Wonik Allegro Hand V5,
Tesollo DG-5F-S). The same expansion added the `availability` column, which turned out to
carry the strongest single finding in this file -- see Coverage.

Treat the rest of the table the same way: it is a research aid to be checked, not a
finished result. `sources.md` lists the unverified sources at the top -- start there.

## Identification and kinematics

| Hand | Manufacturer | Year | Class | Availability | n_dof | n_doa | n_fingers | Actuation | Backdrivable | Joint torque sensing |
|---|---|---|---|---|---|---|---|---|---|---|
| 1X NEO hand | 1X Technologies | 2025 | tendon-driven | humanoid-integrated | unclear [conflict] | unclear | 5 | tendon-remote | yes | unclear |
| Ability Hand | PSYONIC Inc | unclear | fully-actuated-rigid | research-product | 6 | 6 | 5 | BLDC-direct | unclear | no |
| Aero Hand Open | TetherIA | 2025 | tendon-driven | open-source | 16 | 7 | 5 | tendon-remote | yes | unclear |
| AGILINK OmniHand 3 Ultra-T | AGILINK (spin-off of AGIBOT, Shanghai; independent since Jan 2026) | 2026 | tendon-driven | research-product | 22 [conflict] | 22 | unclear | tendon-remote | unclear | unclear |
| BarrettHand BH8-282 | Barrett Technology, Inc. | unclear | underactuated | research-product | 8 | 4 | 3 | servo | no | yes |
| DexHand | The Robot Studio (original design, Rob Knight); build/software maintained by IoT Design Shop (Trent Shumay) | 2022 | tendon-driven | open-source | 24 | 19 [conflict] | 5 | tendon-remote | unclear | unclear |
| Figure 03 Hand | Figure AI | 2025 | unclear | humanoid-integrated | unclear [conflict] | unclear | 5 | unclear | unclear | unclear |
| Franka Hand | Franka Robotics (formerly Franka Emika) | unclear | parallel | research-product | 2 | 1 | 2 | unclear | unclear | unclear |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | Beijing Inspire-Robots Technology Co., Ltd. | unclear | underactuated | research-product | 6 | 6 | 5 | servo | no | unclear |
| LEAP Hand | Carnegie Mellon University (open-source design; component kits distributed via ROBOTIS) | 2023 | fully-actuated-rigid | open-source | 16 | 16 | 4 | servo | unclear | yes |
| Linker Hand L20 | LinkerBot / Beijing Linker Technology | unclear | underactuated | research-product | 21 | 16 | 5 | other | unclear | unclear |
| ORCA Hand | ETH Zurich Soft Robotics Lab (Christoph, Eberlein, Katsimalis, Roberti, Sympetheros, Vogt, Liconti, Yang, Cangan, Hinchet, Katzschmann); commercialized/distributed via ORCA Dexterity (orcahand.com) | 2025 | tendon-driven | open-source | 17 | 17 | 5 | tendon-remote | unclear | no |
| Robot Era XHand1 | Robot Era (Xingdong Era), Beijing | 2024 | fully-actuated-rigid | research-product | 12 | 12 | 5 | BLDC-direct | yes | yes [conflict] |
| Robotiq 2F-85 | Robotiq | unclear | parallel | research-product | 4 | 1 | 2 | BLDC-direct | unclear | unclear |
| RUKA | New York University (Pinto Lab / General Robotics Lab) | 2025 | tendon-driven | open-source | 15 | 11 | 5 | tendon-remote | unclear | unclear |
| Shadow DEX-EE | Shadow Robot Company (developed in collaboration with Google DeepMind) | 2024 | tendon-driven | research-product | 12 | 12 | 3 | tendon-remote | unclear | yes |
| Shadow Dexterous Hand (E series) | Shadow Robot Company | 2005 | tendon-driven | research-product | 24 [conflict] | 20 [conflict] | 5 | tendon-remote | unclear | yes |
| Sharpa Wave | Sharpa Robotics (Sharpa) | 2025 | fully-actuated-rigid | research-product | 22 | 22 | 5 | unclear | unclear | yes |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | SCHUNK GmbH & Co. KG | unclear | underactuated | research-product | 20 | 9 | 5 | servo | unclear | unclear |
| Tesla Optimus Gen 3 hand | Tesla, Inc. | 2025 [conflict] | tendon-driven | humanoid-integrated | 22 [conflict] | 25 [conflict] | 5 | tendon-remote | unclear | unclear |
| Tesollo DG-5F-S (20-DoF) | Tesollo Inc. (South Korea) | 2026 | fully-actuated-rigid | research-product | 20 | 20 | 5 | other | yes [conflict] | unclear |
| Unitree Dex5-1 | Unitree Robotics | 2025 | underactuated | research-product | 20 | 16 | 5 | unclear | yes | yes |
| Wonik Allegro Hand (V4) | Wonik Robotics | 2008 | fully-actuated-rigid | research-product | 16 | 16 | 4 | BLDC-direct | unclear | unclear |
| Wonik Allegro Hand V5 | Wonik Robotics | 2024 [conflict] | fully-actuated-rigid | research-product | 9 | 9 | 3 | BLDC-direct | unclear | unclear |
| Wuji Hand 2 | Wuji Technology (Wuji Tech; parent Pan-Motor) | 2026 | fully-actuated-rigid | research-product | 20 | 20 | 5 | BLDC-direct | yes | unclear |

## Performance

| Hand | Fingertip force (N) | Payload (kg) | Mass (g) | Repeatability (mm) | Control freq (Hz) | Comms |
|---|---|---|---|---|---|---|
| 1X NEO hand | 45 | unclear | unclear | 0.2 | unclear | unclear |
| Ability Hand | unclear | unclear | 490 [conflict] | unclear | unclear | I2C / UART / RS485 / BLE / analog (EMG electrodes) |
| Aero Hand Open | 10 | unclear | 389 | unclear | unclear | USB 2.0 |
| AGILINK OmniHand 3 Ultra-T | unclear | 5 | 500 | unclear | unclear | CANFD/EtherCAT |
| BarrettHand BH8-282 | unclear | 6 | 980 [conflict] | unclear | unclear | CAN, RS-232 (USB adapters provided) |
| DexHand | unclear | unclear | unclear | unclear | unclear | USB serial (direct text command protocol) and Bluetooth Low Energy (BLE streaming + UART service), via Arduino Nano RP2040 Connect firmware; ROS 2 (Humble) packages for description/gesture control/serial bridge |
| Figure 03 Hand | unclear | unclear | unclear | unclear | unclear | unclear |
| Franka Hand | 70 | 3 | 730 [conflict] | unclear | unclear | proprietary (power + data via robot flange connector, no external cabling) |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | 10 | unclear | 540 | 0.2 | 163 | RS485 (default, 115200 bps, MODBUS-compatible register protocol); RS232 and CAN available as customized interfaces |
| LEAP Hand | 19.5 | unclear | 595 | unclear | unclear | USB via U2D2 controller, DYNAMIXEL Protocol 2.0 (RS485/TTL to servos), ROS / Python / C++ APIs |
| Linker Hand L20 | 20 | 10 | 1100 | 0.2 | unclear | CAN/RS-485 [conflict] |
| ORCA Hand | unclear | 10.5 | 1200 | unclear | unclear | USB serial to Dynamixel or Feetech servo bus (auto-detected); baudrate 1 Mbps for hardware v2, 3 Mbps for v1; ROS2 used for higher-level experiment integration |
| Robot Era XHand1 | 15 | 25 [conflict] | 1100 | unclear | 83 | EtherCAT; RS-485 |
| Robotiq 2F-85 | unclear | 5 | 925 | 0.05 [conflict] | unclear | RS-485 (Modbus RTU); USB |
| RUKA | 4.2 [conflict] | 6 [conflict] | unclear | unclear | 40 [conflict] | USB |
| Shadow DEX-EE | 8 | unclear | 4100 | unclear | 1000 | EtherCAT |
| Shadow Dexterous Hand (E series) | unclear | 5 | 4300 | unclear | 1000 | EtherCAT |
| Sharpa Wave | 20 | 40 | 1200 [conflict] | 1 | 500 | Ethernet (Gigabit Ethernet per one source) |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | unclear | 0.85 [conflict] | 1300 [conflict] | unclear | unclear | RS-485 [conflict] |
| Tesla Optimus Gen 3 hand | unclear | unclear | unclear | unclear | unclear | unclear |
| Tesollo DG-5F-S (20-DoF) | 19.4 | 7 [conflict] | 880 | unclear | 500 | EtherNet (TCP/IP); Modbus (RTU, TCP) |
| Unitree Dex5-1 | 10 | 4.5 [conflict] | 1100 [conflict] | 1 | 1000 | USB2.0 |
| Wonik Allegro Hand (V4) | unclear | 5 | 1080 [conflict] | unclear | 333 | CAN |
| Wonik Allegro Hand V5 | unclear | 12 | 1050 | unclear | 500 | CAN |
| Wuji Hand 2 | 15 | unclear | 745 [conflict] | unclear | 1000 | Ethernet 100BASE-TX (1000BASE-T per one reseller) [conflict] |

## Sensing

| Hand | Tactile present | Tactile type | Tactile coverage | Tactile taxels |
|---|---|---|---|---|
| 1X NEO hand | yes | unclear | fingertip+phalanx | unclear |
| Ability Hand | yes | resistive | fingertip | 30 |
| Aero Hand Open | no | none | none | 0 |
| AGILINK OmniHand 3 Ultra-T | yes | unclear | full-hand | unclear |
| BarrettHand BH8-282 | optional | capacitive | full-hand | 96 |
| DexHand | no | none | none | unclear |
| Figure 03 Hand | yes | unclear | fingertip | unclear |
| Franka Hand | no | none | none | 0 |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | yes | force-torque-only | fingertip | 6 |
| LEAP Hand | no | none | none | unclear |
| Linker Hand L20 | yes | resistive | unclear | unclear [conflict] |
| ORCA Hand | yes | resistive | fingertip | 5 |
| Robot Era XHand1 | yes | unclear | fingertip | 600 |
| Robotiq 2F-85 | no | none | none | 0 |
| RUKA | no | none | none | unclear |
| Shadow DEX-EE | yes | vision-based | fingertip+phalanx | unclear |
| Shadow Dexterous Hand (E series) | optional | force-torque-only | fingertip | unclear |
| Sharpa Wave | yes | vision-based | fingertip | 1000 |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | no | none | none | 0 |
| Tesla Optimus Gen 3 hand | yes | unclear | fingertip | unclear |
| Tesollo DG-5F-S (20-DoF) | optional | unclear | fingertip | unclear |
| Unitree Dex5-1 | optional | unclear | full-hand | 94 |
| Wonik Allegro Hand (V4) | optional | force-torque-only | none | unclear |
| Wonik Allegro Hand V5 | yes | capacitive [conflict] | fingertip | unclear |
| Wuji Hand 2 | yes | force-torque-only | fingertip | unclear |

## Cost and openness

| Hand | Price (USD) | Price year | Open CAD/BOM | Sim MJCF | Sim URDF | menagerie_dir |
|---|---|---|---|---|---|---|
| 1X NEO hand | unclear | unclear | no | no | no | none |
| Ability Hand | unclear | unclear | no | no | yes | none |
| Aero Hand Open | 314 [conflict] | 2025 | yes | yes | yes | tetheria_aero_hand_open |
| AGILINK OmniHand 3 Ultra-T | unclear | unclear | no | no | no | none |
| BarrettHand BH8-282 | unclear | unclear | unclear | no | unclear | none |
| DexHand | 300 | 2022 | yes | no | yes | none |
| Figure 03 Hand | unclear | unclear | no | no | no | none |
| Franka Hand | unclear | unclear | no | yes | yes | franka_emika_panda |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | unclear | unclear | no | no | unclear | none |
| LEAP Hand | 2000 [conflict] | 2023 | yes | yes | yes | leap_hand |
| Linker Hand L20 | 9999 [conflict] | 2026 | no | no | yes | none |
| ORCA Hand | unclear | unclear | yes | no | yes | none |
| Robot Era XHand1 | 16800 [conflict] | 2026 | unclear | no | no | none |
| Robotiq 2F-85 | 5825 | 2026 | no | yes | yes | robotiq_2f85; robotiq_2f85_v4 |
| RUKA | 1300 [conflict] | 2025 | yes | no | unclear | none |
| Shadow DEX-EE | unclear | unclear | no | yes | unclear | shadow_dexee |
| Shadow Dexterous Hand (E series) | unclear | unclear | no | yes | unclear | shadow_hand |
| Sharpa Wave | 50000 | 2026 | partial | yes | yes | sharpa_wave |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | unclear | unclear | unclear | no | unclear | none |
| Tesla Optimus Gen 3 hand | unclear | unclear | no | no | no | none |
| Tesollo DG-5F-S (20-DoF) | 7645 | 2026 | partial | yes | yes | none |
| Unitree Dex5-1 | unclear | unclear | partial | no | yes | none |
| Wonik Allegro Hand (V4) | unclear | unclear | no | yes [conflict] | unclear | wonik_allegro [conflict] |
| Wonik Allegro Hand V5 | unclear | unclear | no | no | no | none |
| Wuji Hand 2 | 19500 | 2026 | partial | yes | yes | none |

## Coverage

Recomputed directly from `hands.csv` after the expansion, not extrapolated from the
15-hand pass.

- **Total cells scored:** 625 (25 hands x 25 non-identifier columns; `hand_name`,
  `manufacturer`, `primary_citation`, `spec_source_keys`, and `notes` are excluded as
  identifiers/provenance, not data points).
- **`unclear` cells:** 175 (28.0%). The 15-hand pass was 27.2%, so adding ten of the
  newest hands in the field left the overall documentation rate essentially unchanged --
  recency did not improve it.
- **Per-column coverage, worst first** (cells recorded as `unclear`, including
  `unclear`-prefixed conflict notes):

| Column | Unclear | Total | % unclear |
|---|---|---|---|
| `repeatability_mm` | 19 | 25 | 76.0% |
| `backdrivable` | 17 | 25 | 68.0% |
| `joint_torque_sensing` | 16 | 25 | 64.0% |
| `price_usd` | 15 | 25 | 60.0% |
| `price_year` | 15 | 25 | 60.0% |
| `control_freq_hz` | 14 | 25 | 56.0% |
| `tactile_taxels` | 14 | 25 | 56.0% |
| `fingertip_force_n` | 12 | 25 | 48.0% |
| `payload_kg` | 10 | 25 | 40.0% |
| `sim_model_urdf` | 7 | 25 | 28.0% |
| `tactile_type` | 7 | 25 | 28.0% |
| `year_introduced` | 7 | 25 | 28.0% |
| `mass_g` | 5 | 25 | 20.0% |
| `actuation` | 4 | 25 | 16.0% |
| `comms` | 3 | 25 | 12.0% |
| `open_cad_bom` | 3 | 25 | 12.0% |
| `n_doa` | 2 | 25 | 8.0% |
| `n_dof` | 2 | 25 | 8.0% |
| `hand_class` | 1 | 25 | 4.0% |
| `n_fingers` | 1 | 25 | 4.0% |
| `tactile_coverage` | 1 | 25 | 4.0% |

- **Fully covered columns** (0% unclear): `availability`, `tactile_present`,
  `sim_model_mjcf`, `menagerie_dir`.

The two worst columns are unchanged from the 15-hand pass: **19 of 25 hands do not publish
a repeatability figure, and 17 of 25 do not state whether the hand is backdrivable** --
both first-order inputs for contact-rich RL policies, and neither reliably in vendor
literature. `joint_torque_sensing` (64%) rose into third place, largely because several
new vendors describe a torque *control mode* or current-based torque *estimation* without
ever confirming a dedicated torque sensor; the stubs record `unclear` rather than
accepting the control-mode claim as sensor evidence.

`tactile_taxels` deteriorated sharply (40% -> 56%) even though tactile-equipped hands grew
from 6 to 13. Vendors increasingly advertise tactile sensing without publishing a channel
count or naming a transduction technology: `tactile_type` is `unclear` for the Optimus,
Figure 03, NEO, OmniHand Ultra-T, XHand1, Dex5-1, and DG-5F-S rows. **Tactile sensing is
now a marketing claim more often than it is a specification.**

### Headline finding: documentation quality tracks availability class

This is the reason the `availability` column was added, and it is the strongest single
number in the file.

| `availability` | Hands | `unclear` cells | Rate |
|---|---|---|---|
| `humanoid-integrated` | 3 | 39 / 75 | **52.0%** |
| `research-product` | 17 | 107 / 425 | 25.2% |
| `open-source` | 5 | 29 / 125 | 23.2% |

**The most publicized hands in the field are the least documented, by a factor of two.**
The three humanoid-integrated hands -- Tesla Optimus Gen 3, Figure 03, and 1X NEO -- are
the ones driving current investment, press, and student interest, and they are the ones
for which basic mechanical specification is unavailable. Concretely: not one of the three
publishes a hand mass, a payload, a control frequency, or a communications interface, and
two of the three do not publish a DoF count that can be traced to a first-party source at
all.

Figure 03 is the extreme case. Both first-party Figure AI pages were fetched in full and
searched for any digit adjacent to "DoF" or "degrees of freedom"; neither contains one.
The circulating figures ("16 DoF per hand", "20 DoF total") are aggregator-only and
irreconcilable in both value and counting convention. The single firm first-party number
Figure publishes about the hand is a tactile *detection threshold* ("forces as small as
three grams of pressure") -- which several secondary sources are already at risk of
converting into a fingertip force *output* rating. Those are opposite quantities.

The consequence for the survey is direct. A cost-capability frontier cannot include these
hands: they have no price because they are not sold, and no capability axis with enough
populated cells to place them. Excluding them silently would misrepresent the field;
plotting them would fabricate data. The `availability` column lets the frontier plot the
17 `research-product` and 5 `open-source` hands honestly, and report the
`humanoid-integrated` three as a documented exclusion with a measured justification.

## Conflicts

### "DoF" is not a well-defined column across the hand literature

**Corrected 2026-08-06 during verification.** An earlier draft of this section claimed the
IOP survey "silently collapses" the Shadow Hand's underactuation. That claim was checked
directly against the publisher page and **it is false**. It is retained here in corrected
form because the correction is more useful than the original claim, and because a survey
that gets caught making this error about another survey has no defense left.

The Shadow Dexterous Hand (E series) is documented as **24 joints driven by 20 tendon
motors** by the vendor's technical specification (`shadow-2021-datasheet`) and by both
OpenAI papers that used the physical hand -- "Learning Dexterous In-Hand Manipulation"
(`andrychowicz-2018-inhand`) and "Solving Rubik's Cube with a Robot Hand"
(`openai-2019-rubiks`). The DIP and PIP joints of each finger are mechanically coupled, so
20 actuators drive 24 joints.

Competing survey #2 (`lin-2025-iopreview`) reports the "Shadow Motor Hand" as
**DoF = 20, DoA = 20** -- but its Table 7 carries a *separate* joints column reading
**24**, and its body text states the hand "contains 24 joints" whose DIP and PIP joints
"are coupled, resulting in 20 DoF." The survey is therefore internally consistent and
explicit. It defines DoF as *independent freedoms after coupling*; the vendor and the
OpenAI papers define it as *joint count before coupling*. Both are defensible. Neither is
hidden.

The real finding is the one underneath: **`n_dof` is not a portable column.** The same
physical hand is truthfully 24 DoF or 20 DoF depending on a definition that most sources
never state, and the disagreement is invisible unless you read the surrounding prose rather
than the comparison table. Any survey that aggregates `n_dof` across sources -- including
ours -- is silently mixing two incompatible conventions.

This has a direct consequence for `../survey/coding-schema.md`. That schema already
predicts inter-rater trouble on `backdrivable`, `platform_cost_usd`, and
`replicated_by_others`, but **not** on `n_dof`, which reads as an objective integer. It is
not. Before Tier-1 coding starts, §B needs an explicit tie-break rule -- recommended:
`n_dof` counts **kinematic joints before coupling**, `n_doa` counts **independent
actuators**, and any paper reporting post-coupling DoF gets recoded to the joint count with
the discrepancy logged. Without that rule, three coders will produce three different Shadow
rows and the underactuation signal the schema is built on becomes noise.

`hands.csv` records this row as `24 [conflict]` / `20 [conflict]` so the ambiguity stays
visible rather than being resolved by whichever source was read last.

**The expansion made this worse, not better.** Three of the ten new hands hit the same trap
in a new way -- the **wrist boundary**. AGILINK states "22 active DoF plus a 3-DoF wrist";
1X states "25 DoF" comprising "22 in the fingers and palm, plus 3 at the wrist"; Tesla's
patent analysis describes "22 DoF" that already *includes* 2 wrist DoF. The same hand can
therefore be 22 or 25 depending on whether the wrist is counted, and none of the three
sources flags the choice. The tie-break rule above needs a second clause: **the wrist is
not part of the hand**, and any figure that bundles it is recoded with the discrepancy
logged.

A fourth variant appeared that the rule does not currently cover at all: the Tesla row has
`n_doa` (25) **greater than** `n_dof` (22) -- 23 actuators driving 20 finger DoF. That is
overactuation (antagonistic tendon pairs), not the underactuation the schema's
`n_dof != n_doa` signal is designed to detect. A coder applying the current schema would
read that row as a data-entry error. It is not.

### Second finding: the MuJoCo Menagerie Allegro model is V3, not V4

Discovered while researching the V5 row and confirmed by reading
`mujoco_menagerie/wonik_allegro/README.md` directly from this repository's checkout: the
file is titled **"Allegro Hand V3 Description (MJCF)"**. The V4 row in `hands.csv` had
claimed that directory unqualified.

This matters more than a mislabelled cell. `docs/survey/sim_fidelity.csv` audits Menagerie
models against manufacturer datasheets, and the Allegro comparison was being run against
**V4 vendor specifications for a V3 model**. Any discrepancy that audit surfaces for the
Allegro is therefore uninterpretable until the generation is pinned down -- a V3-vs-V4
hardware difference and a modelling error are indistinguishable in the current output.

Recorded as `wonik_allegro [conflict]` and `sim_model_mjcf: yes [conflict]` on the V4 row
rather than reassigned, since no row in this table can correctly claim that directory. The
V5 row claims `none`. This is exactly the class of error the sim-fidelity audit exists to
catch, and it was caught by reading the local file rather than the vendor page.

### Third finding: "V5" does not mean what a version number implies

Wonik Robotics currently sells three products with "V5" in the name, and the unqualified
one is a *downgrade* in DoF from V4:

- **Allegro Hand V5** -- 3 fingers, 9 DoF (this is the plain, unsuffixed name)
- **Allegro Hand V5 Plus** -- 4 fingers, 16 DoF (DoF-parity with V4)
- **Allegro Hand V5 Sense** -- launched ~May 2026, no spec page found

Any paper citing "Allegro Hand V5" without a suffix is ambiguous among three current
products differing by a factor of nearly two in DoF. Given how heavily the Allegro is used
in the manipulation literature, this is a live coding hazard for Tier-1: `hand_name` alone
will not disambiguate the platform, and the DoF column will silently mix 9 and 16.

### All other conflicts noted across the stubs

| Hand | Field | Value A (source) | Value B (source) |
|---|---|---|---|
| Shadow Dexterous Hand | n_dof / n_doa | 24 / 20 -- datasheet, Wikipedia, both OpenAI papers (`shadow-2021-datasheet`, `wikipedia-2026-shadowhand`, `andrychowicz-2018-inhand`, `openai-2019-rubiks`) | 20 / 20 -- competing survey #2 (`lin-2025-iopreview`), see headline finding above |
| Shadow Dexterous Hand | Tactile sensor name | "Pressure Sensor Tactile (PST)," fitted as standard (`shadow-2021-datasheet`, 2021) | "Shadow Tactile Fingertip (STF)," "2 fitted standard, up to 5 maximum" (`shadow-2026-productpage`, current) -- possible renaming or hardware revision, unresolved |
| BarrettHand BH8-282 | mass_g | 980 g -- datasheet + ROS Components (`barrett-2013-bh8-282-datasheet`, `roscomponents-2025-bh8-282-price`) | 1,180 g -- Robosklep reseller listing (`robosklep-2025-bh8-282`) |
| BarrettHand BH8-282 | n_dof / n_doa terminology | 8 axes / 4 motors (datasheet convention, `barrett-2013-bh8-282-datasheet`) | "three fingers and four DoFs" -- paper uses DoF to mean actuated freedoms (`chen-2025-benchmarking-multiobject`); terminological, not a factual disagreement |
| DexHand | n_doa | 19 powered joints per originating README (`robotstudio-2022-v1readme`, corroborated by `therobotstudio-2026-home`, `humanoidguide-2026-dexhandv23`) | 18 servo indices actually wired in default firmware (`iotdesignshop-2024-ble`) -- the 19th is optional |
| DexHand | mass_g | "~700-1,000 g" hedged aggregator estimate (`humanoidguide-2026-dexhandv23`) | 4,356 g summed from official URDF link masses, judged unreliable (includes an implausible 2,275 g single link) (`iotdesignshop-2024-urdf`) -- neither used |
| Franka Hand | mass_g | 730 g -- vendor product page (`franka-2026-hand-product-page`) | 700 g -- QVIRO aggregator (`qviro-2026-franka-emika-hand-specs`) |
| Inspire RH56 | mass_g | 540 g, DFX variant (`knoxlabs-2026-rh56dfx`) | 540 g, BFX variant (`knoxlabs-2026-rh56bfx`) -- identical figure across two mechanically-differentiated variants, uncorroborated by the vendor manual, flagged as possibly a shared reseller template |
| Inspire RH56 | force overshoot magnitude | "16-18% force limit overshoot at high speed" (one extraction of `tan-2026-rh56dfx-characterization`) | "+1618%" (second extraction of the same source) -- treated as a parsing artifact, not a real disagreement |
| LEAP Hand | price_usd | $2,000, fully assembled, 2023 (`shaw-2023-leap`) | $1,796.87, unassembled parts bundle, 2026 (`robotis-2026-bundle`) -- different bundles of goods, not reconciled |
| ORCA Hand | price_usd | ~$2,000-2,200 self-build BOM, 2025 (`christoph-2025-orca`, `roboticscenter-2026-orcahand`) | $4,500 fully assembled (2026, `robotis-2026-orcahand`); commercial lineup $1,500-$7,100 across trims (`robohorizon-2026-orcalineup`, `robozaps-2026-orcaspecs`) -- different products/years, none entered in `price_usd` |
| ORCA Hand | tactile_taxels | 5 (one FSR per fingertip), paper-verified base hand (`christoph-2025-orca`) | 351 (Hall-effect "Touch" variant), not confirmed against a first-party spec sheet (`robohorizon-2026-orcalineup`, `robozaps-2026-orcaspecs`) -- not merged in |
| Ability Hand (PSYONIC) | mass_g | 490 g -- vendor product page (`psyonic-2026-ability-hand-page`) | 470 g -- Humanoid.guide aggregator (`humanoidguide-2026-ability-product`) |
| Ability Hand (PSYONIC) | price_usd | $20,000, no year stated (`humanoidguide-2026-ability-product`) | $15,000-$20,000 range, unverified WebSearch-only snippet -- not entered per the price_year-mandatory rule |
| Robotiq 2F-85 | repeatability_mm | 0.05 mm -- official instruction manual (`robotiq-2019-2f85-2f140-instruction-manual`) | 0.025 mm -- unattributed WebSearch aggregate |
| Robotiq 2F-85 | actuation type | "pneumatic" -- one automated extraction of the manual page | "Electric (24V, 2A)" -- current product page (`robotiq-2026-product-page`) -- first extraction treated as an error, not used |
| RUKA | fingertip_force_n | 4.2 N max | 2.74 N pinch -- likely two distinct measured quantities, both via secondary summaries of `zorin-2025-ruka` |
| RUKA | payload_kg | 6 kg power grasp | 6.03 kg payload capacity / 1.5 kg demo lift -- three figures across secondary summaries of the same paper, unclear if consistent |
| RUKA | control_freq_hz | 40 Hz direct control | 25 Hz learned controller / 15 Hz data-collection loop -- likely different operating modes |
| RUKA | price_usd | "under $1,300," 2025 (`zorin-2025-ruka`, `ruka-2025-project-site`) | $2,000 in one secondary summary, possibly conflated with RUKA-v2's own $1,500 (`liu-2026-rukav2`) |
| Schunk SVH | payload_kg | 0.85 kg -- comparative survey table (`imitation-survey-2025-svh`) | ~4 kg -- third-party blog estimate (`standardbots-2026-svh-blog`) |
| Schunk SVH | mass_g | 1,300 g -- two agreeing sources (`roscomponents-2026-svh-specs`, `imitation-survey-2025-svh`) | 1,400 g -- third-party blog (`standardbots-2026-svh-blog`) |
| Schunk SVH | comms | RS-485 -- official operating manual (`schunk-2026-svh-manual`) | "CANopen, EtherCAT" -- third-party blog (`standardbots-2026-svh-blog`) |
| Schunk SVH | fingertip force | "up to 1200 N" (prose) vs "20-140 N" (spec table) -- both from the *same* blog page (`standardbots-2026-svh-blog`), internally inconsistent |
| Sharpa Wave | mass_g | 1,200 g -- vendor page + Humanoids Daily (`sharpa-2026-wave-product-page`, `humanoidsdaily-2025-sharpawave-shipping`) | 1,300 g -- CNX Software (`cnx-2026-sharpawave`) |
| Sharpa Wave | tactile force range | "0-50 N range, 0.02 N sensitivity" (one extraction of `sharpa-2026-wave-product-page`) | "0-30 N range, 0.005 N sensitivity" (second extraction of the same page) -- not resolved |
| Wonik Allegro Hand (V4) | mass_g | 1,080 g -- vendor V4 page + Wevolver (`wonik-2026-v4productpage`, `wevolver-2026-allegrospec`) | 900 g -- competing survey #2 (`lin-2025-iopreview`), possibly an older generation |
| Wonik Allegro Hand (V4) | max joint torque | 0.70 Nm -- official V4 page (`wonik-2026-v4productpage`) | 0.17 Nm -- Wevolver, hand version unspecified (`wevolver-2026-allegrospec`) |
| Wonik Allegro Hand (V4) | menagerie_dir / sim_model_mjcf | `wonik_allegro` claimed as the V4 model | Menagerie README read locally is titled "Allegro Hand V3 Description (MJCF)" (`menagerie-wonik-allegro-readme`) -- see second headline finding |
| Aero Hand Open (TetherIA) | price_usd | $314, kit/base price, 2025 (`cryptobriefing-2026-tetheria-aero-hand`) | $720, "Assembled" SKU, no year stated (`tetheria-2026-shop-aero-hand-open`) -- likely kit vs. assembled, not reconciled |
| Tesla Optimus Gen 3 | Whether the design ships | Patent analysis "strongly suggests" it is headed to production (`gearmusk-2026-handpatent`) | Musk reportedly said April 2026 the design "didn't actually work" -- rolling-contact finger joints failed durability testing, already replaced before the patent published (`wetalktesla-2026-didntwork`) -- unresolved; no first-party Tesla confirmation either way |
| Tesla Optimus Gen 3 | n_dof composition | 22 total = 20 finger + 2 wrist (`droids-2026-forearm`, `teslarati-2026-v3patents`, `gearmusk-2026-handpatent`) | "22 in the hand alone, plus 3 more in wrist/forearm, 25 combined" -- a second search-synthesis reading; wrist boundary unstated in both |
| Tesla Optimus Gen 3 | year_introduced | Patent priority 2024-10-10; press treats it as a 2025 development | Patent text published/analyzed April 2026; a "V3 hand" shown at the 2025 shareholder meeting was later said to be a V2 part -- no year cleanly represents "introduction" |
| Figure 03 | n_dof | "16 DoF per hand" (`humanoidapplications-2026-figure03`) | "20 DoF total (5-finger hands)" (`humanoidpress-2026-figure03db`) -- irreconcilable in value *and* convention; neither traceable to any first-party Figure AI page, both of which were fetched in full and contain no DoF figure at all |
| Figure 03 | tactile sensitivity vs fingertip force | "detect forces as small as three grams of pressure" -- a detection *threshold* (`figure-2025-figure03-blog`) | at risk of being read as a force *output* rating; the two are opposite quantities and `fingertip_force_n` is left `unclear` rather than unit-converted |
| 1X NEO | n_dof / hardware generation | "22-degree of freedom five-finger hands" at the Oct 2025 consumer launch (`dronexl-2025-neo-price`) | "25 DoF, tendon-driven" -- 22 finger/palm + 3 wrist -- in the Jul 2026 "NEO's Hands" announcement (`1x-2026-neos-hands`, `forbes-2026-neo-hands`); redesign vs retrofit vs counting change is unresolved |
| 1X NEO | control_freq_hz | ~5 Hz widely quoted (`1x-2026-redwood-ai`, `therobotreport-2026-redwood`) -- but this is the Redwood AI *policy inference* rate | no hand servo-loop rate is published anywhere; the 5 Hz figure is deliberately NOT used, since conflating a model's decision rate with a hardware control loop would misrepresent both |
| Wuji Hand 2 | mass_g | 745 +/- 10 g -- vendor docs + reseller (`wuji-2026-docs-overview`, `usrobotstore-2026-wujihand2`) | "around 0.5 kg" -- secondary blog that itself flags its specs as unverified company claims (`revolutioninai-2026-wujihand`) |
| Wuji Hand 2 | comms | Ethernet 100BASE-TX (`wuji-2026-docs-overview`, `usrobotstore-2026-wujihand2`) | Ethernet 1000BASE-T (`aifitlab-2026-wujihand2`) -- co-occurs with a 12 V vs 16-58 V supply-voltage disagreement between the same two sources |
| Wuji Hand 2 | Gen-1 vs Gen-2 conflation | Gen-1 "Wuji Hand" (Sept 2025): 10 kg payload, +/-1 mm repeatability, <600 g (`humanoidsdaily-2025-wujihand`) | No Hand-2-specific figures published for those fields; Gen-1 numbers deliberately NOT carried over, so `payload_kg` and `repeatability_mm` stay `unclear`. The 15 N fingertip force is Hand-2-sourced but identical to the Gen-1 figure -- possible reseller copy-paste, flagged |
| AGILINK OmniHand 3 Ultra-T | tactile_type | Sibling SKU Ultra-M is explicitly vision-based per fingertip (`agilink-2026-ultra-m-product-page`, `spectrum-2026-agilink-contact`) | Ultra-T states only "full-hand distributed 3D tactile sensing" + an in-palm camera; modality never named -- recorded `unclear` rather than inherited by family resemblance |
| AGILINK OmniHand 3 Ultra-T | price_usd | Storefront prices OmniHand 2025 ($4,420), 2025 w/Tactile ($5,360), Pro 2025 ($14,610) (`store-agibot-2026-dexterous-hand`) | Neither Ultra-T nor Ultra-M appears in any storefront at any price -- the flagship SKUs are the ones with no cost data at all |
| AGILINK OmniHand 3 Ultra-T | Vendor identity | AGILINK describes itself as independent since Jan 2026 (`agilink-2026-about`) | Press and the storefront still brand the line as AGIBOT's, and the store remains on `store.agibot.com` -- brand separation incomplete, unresolved |
| Linker Hand L20 | tactile_taxels | "6x12 array, 72 cells, 200 FPS" -- repeated across multiple WebSearch snippets, never a verified page fetch | The one directly-verified L20 spec page states the taxel count is "not specified" (`linkerbot-2026-l20-openelab`) -- recorded `unclear` rather than asserting the circulating number |
| Linker Hand L20 | price_usd | $9,999 (`linkerbot-2026-l20-aifitlab`) | $12,183.92 "L20 (Pro)" (`robotsusa-2026-linkerbot-catalog`) and EUR 13,077.90 (`linkerbot-2026-l20-extendrobotics`, unverified) -- may be different trims rather than one disputed number |
| Linker Hand L20 | comms / control_freq_hz | CAN / RS-485, verified (`linkerbot-2026-l20-openelab`, `linkerbot-2026-l20-aifitlab`) | RobotShop titles add "EtherCAT" (unverified, 403); and a verified "600 kHz communication rate" reads as a bus baud rate, not a control-loop Hz -- not reinterpreted, left `unclear` |
| Linker Hand L20 | Model naming | The 25-joint tendon-driven SKU is called "L30" by `linkerbot-2025-pandaily-profile` and `robotsusa-2026-linkerbot-catalog` | ...and "L25" by other listings and repo names -- treated as one SKU under two names, not merged into the L20 row |
| Unitree Dex5-1 | price_usd | $25,000 -- individual-unit reseller listing (`robostore-2025-dex5-1-product-page`) | $6,000 -- another reseller (`humanoidguide-2025-dex5-1-product-page`) -- ~4x apart with no bundle distinction found and no Unitree list price; left `unclear` |
| Unitree Dex5-1 | mass_g | 1,100 g -- vendor page, fetched twice (`unitree-2025-dex5-1-product-page`) | 1,000 g -- three independent secondary/reseller sources agree against the vendor |
| Unitree Dex5-1 | availability | Stub recorded `humanoid-integrated` (marketed as an end-effector for G1/H1/H1-2/H2) | Corrected to `research-product` on merge: the same stub documents standalone individual-unit sale, and `humanoid-integrated` is reserved for hands not separately sold |
| Robot Era XHand1 | price_usd | $16,800 with tactile / $6,000 without (`aifitlab-2026-xhand1-product-page`) | flat $14,000, configuration unstated (`humanoidguide-2026-xhand1-product-page`) -- neither is a manufacturer page; robotera.com returned only a header banner on fetch |
| Robot Era XHand1 | joint_torque_sensing | `yes` recorded, but on the basis of current-based torque *estimation* ("current (torque) monitored at each joint") | No source confirms a dedicated strain-gauge torque sensor -- the two are not equivalent and no source distinguishes them |
| Robot Era XHand1 | payload_kg | 16 kg (palm-left) / 25 kg (palm-up) (`aifitlab-2026-xhand1-product-page`, `humanoidguide-2026-xhand1-product-page`) | "over 5 kg one finger, over 20 kg four fingers, over 24 kg whole hand" -- circulated verbatim across reseller pages but only ever reached via search synthesis, never a verified fetch; not used |
| Wonik Allegro Hand V5 | Which product is "V5" | Plain "V5" = 3 fingers, 9 DoF (`wonik-2026-v5-3f-productpage`) | "V5 Plus" = 4 fingers, 16 DoF (`wonik-2026-v5plusproductpage`); "V5 Sense" launched ~May 2026 with no spec page -- three current SKUs share the name, see third headline finding |
| Wonik Allegro Hand V5 | price_usd | "$11,000" on a page titled "Allegro Hand V5" (`humanoidguide-2026-v5-productpage`) -- but every other spec on that page matches V5 Plus | EUR 25,599 for "V5 Plus w/ Fingertip Sensor" (`mybotshop-2026-v5plus-listing`) -- correct SKU, wrong row; neither assigned, `price_usd` stays `unclear` |
| Wonik Allegro Hand V5 | tactile_type | "capacitive pressure sensor via air pressure" -- direct fetch of the vendor page (`wonik-2026-v5-3f-productpage`) | "pneumatic tactile sensors" -- a search summary of the same product line; possibly the same mechanism worded differently, unresolved |
| Tesollo DG-5F-S | Which "DG-5F" a number describes | DG-5F-S: 880 g, 500 Hz, $7,645 (`knoxlabs-2026-dg5fs-product-page`) | base DG-5F ~1.4 kg, Modbus only (`tesollo-2026-dg5f-news-uid125`); DG-5F-M 1,763 g, 250 Hz (`tesollo-2026-dg5fm-product-page`) -- press routinely drops the suffix |
| Tesollo DG-5F-S | backdrivable | "backdrivable joints" -- two tech-press write-ups (`geeky-gadgets-2026-dg5fs`, `interestingengineering-2026-dg5fs`) | The word does not appear on the vendor's own spec page -- recorded `yes` but sourced only to secondary press |
| Tesollo DG-5F-S | payload_kg | 7 kg rated enveloping grasp (12 kg max) | 1 kg rated pinching grasp (2 kg max) -- a 7x spread within one SKU depending on grip mode; `payload_kg` uses the enveloping figure per the column spec |
| Tesollo DG-5F-S | repeatability | Published only as +/-0.1 degrees per joint (`knoxlabs-2026-dg5fs-product-page`) | No link lengths published to convert to mm -- left `unclear` rather than converted, an example of a spec that exists but not in the schema's units |

Full detail for every row above -- including which value each hand's CSV cell records as
primary -- is in the `notes` column of `hands.csv` and in the corresponding
`_raw/<slug>.md` stub's `## Conflicts noted` section.
