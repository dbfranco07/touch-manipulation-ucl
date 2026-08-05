# Hardware comparison: dexterous hands

Rendered spec tables for the 15 hands in `hands.csv`, split into four themed tables (29
columns will not fit one readable table), followed by coverage statistics and a
consolidated conflicts record. All values are keyed by `hand_name` and traceable to
`sources.md` via `spec_source_keys` in `hands.csv` -- see that file for full provenance,
and the per-hand `_raw/<slug>.md` stub for the field-by-field derivation.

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

Treat the rest of the table the same way: it is a research aid to be checked, not a
finished result. `sources.md` lists 9 unverified sources at the top -- start there.

## Identification and kinematics

| Hand | Manufacturer | Year | Class | n_dof | n_doa | n_fingers | Actuation | Backdrivable | Joint torque sensing |
|---|---|---|---|---|---|---|---|---|---|
| BarrettHand BH8-282 | Barrett Technology, Inc. | unclear | underactuated | 8 | 4 | 3 | servo | no | yes |
| DexHand | The Robot Studio (original design, Rob Knight); build/software maintained by IoT Design Shop (Trent Shumay) | 2022 | tendon-driven | 24 | 19 [conflict] | 5 | tendon-remote | unclear | unclear |
| Franka Hand | Franka Robotics (formerly Franka Emika) | unclear | parallel | 2 | 1 | 2 | unclear | unclear | unclear |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | Beijing Inspire-Robots Technology Co., Ltd. | unclear | underactuated | 6 | 6 | 5 | servo | no | unclear |
| LEAP Hand | Carnegie Mellon University (open-source design; component kits distributed via ROBOTIS) | 2023 | fully-actuated-rigid | 16 | 16 | 4 | servo | unclear | yes |
| ORCA Hand | ETH Zurich Soft Robotics Lab (Christoph, Eberlein, Katsimalis, Roberti, Sympetheros, Vogt, Liconti, Yang, Cangan, Hinchet, Katzschmann); commercialized/distributed via ORCA Dexterity (orcahand.com) | 2025 | tendon-driven | 17 | 17 | 5 | tendon-remote | unclear | no |
| Ability Hand | PSYONIC Inc | unclear | fully-actuated-rigid | 6 | 6 | 5 | BLDC-direct | unclear | no |
| Robotiq 2F-85 | Robotiq | unclear | parallel | 4 | 1 | 2 | BLDC-direct | unclear | unclear |
| RUKA | New York University (Pinto Lab / General Robotics Lab) | 2025 | tendon-driven | 15 | 11 | 5 | tendon-remote | unclear | unclear |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | SCHUNK GmbH & Co. KG | unclear | underactuated | 20 | 9 | 5 | servo | unclear | unclear |
| Shadow DEX-EE | Shadow Robot Company (developed in collaboration with Google DeepMind) | 2024 | tendon-driven | 12 | 12 | 3 | tendon-remote | unclear | yes |
| Shadow Dexterous Hand (E series) | Shadow Robot Company | 2005 | tendon-driven | 24 [conflict] | 20 [conflict] | 5 | tendon-remote | unclear | yes |
| Sharpa Wave | Sharpa Robotics (Sharpa) | 2025 | fully-actuated-rigid | 22 | 22 | 5 | unclear | unclear | yes |
| Aero Hand Open | TetherIA | 2025 | tendon-driven | 16 | 7 | 5 | tendon-remote | yes | unclear |
| Wonik Allegro Hand (V4) | Wonik Robotics | 2008 | fully-actuated-rigid | 16 | 16 | 4 | BLDC-direct | unclear | unclear |

## Performance

| Hand | Fingertip force (N) | Payload (kg) | Mass (g) | Repeatability (mm) | Control freq (Hz) | Comms |
|---|---|---|---|---|---|---|
| BarrettHand BH8-282 | unclear | 6 | 980 [conflict] | unclear | unclear | CAN, RS-232 (USB adapters provided) |
| DexHand | unclear | unclear | unclear | unclear | unclear | USB serial (direct text command protocol) and Bluetooth Low Energy (BLE streaming + UART service), via Arduino Nano RP2040 Connect firmware; ROS 2 (Humble) packages for description/gesture control/serial bridge |
| Franka Hand | 70 | 3 | 730 [conflict] | unclear | unclear | proprietary (power + data via robot flange connector, no external cabling) |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | 10 | unclear | 540 | 0.2 | 163 | RS485 (default, 115200 bps, MODBUS-compatible register protocol); RS232 and CAN available as customized interfaces |
| LEAP Hand | 19.5 | unclear | 595 | unclear | unclear | USB via U2D2 controller, DYNAMIXEL Protocol 2.0 (RS485/TTL to servos), ROS / Python / C++ APIs |
| ORCA Hand | unclear | 10.5 | 1200 | unclear | unclear | USB serial to Dynamixel or Feetech servo bus (auto-detected); baudrate 1 Mbps for hardware v2, 3 Mbps for v1; ROS2 used for higher-level experiment integration |
| Ability Hand | unclear | unclear | 490 [conflict] | unclear | unclear | I2C / UART / RS485 / BLE / analog (EMG electrodes) |
| Robotiq 2F-85 | unclear | 5 | 925 | 0.05 [conflict] | unclear | RS-485 (Modbus RTU); USB |
| RUKA | 4.2 [conflict] | 6 [conflict] | unclear | unclear | 40 [conflict] | USB |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | unclear | 0.85 [conflict] | 1300 [conflict] | unclear | unclear | RS-485 [conflict] |
| Shadow DEX-EE | 8 | unclear | 4100 | unclear | 1000 | EtherCAT |
| Shadow Dexterous Hand (E series) | unclear | 5 | 4300 | unclear | 1000 | EtherCAT |
| Sharpa Wave | 20 | 40 | 1200 [conflict] | 1 | 500 | Ethernet (Gigabit Ethernet per one source) |
| Aero Hand Open | 10 | unclear | 389 | unclear | unclear | USB 2.0 |
| Wonik Allegro Hand (V4) | unclear | 5 | 1080 [conflict] | unclear | 333 | CAN |

## Sensing

| Hand | Tactile present | Tactile type | Tactile coverage | Tactile taxels |
|---|---|---|---|---|
| BarrettHand BH8-282 | optional | capacitive | full-hand | 96 |
| DexHand | no | none | none | unclear |
| Franka Hand | no | none | none | 0 |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | yes | force-torque-only | fingertip | 6 |
| LEAP Hand | no | none | none | unclear |
| ORCA Hand | yes | resistive | fingertip | 5 |
| Ability Hand | yes | resistive | fingertip | 30 |
| Robotiq 2F-85 | no | none | none | 0 |
| RUKA | no | none | none | unclear |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | no | none | none | 0 |
| Shadow DEX-EE | yes | vision-based | fingertip+phalanx | unclear |
| Shadow Dexterous Hand (E series) | optional | force-torque-only | fingertip | unclear |
| Sharpa Wave | yes | vision-based | fingertip | 1000 |
| Aero Hand Open | no | none | none | 0 |
| Wonik Allegro Hand (V4) | optional | force-torque-only | none | unclear |

## Cost and openness

| Hand | Price (USD) | Price year | Open CAD/BOM | Sim MJCF | Sim URDF | menagerie_dir |
|---|---|---|---|---|---|---|
| BarrettHand BH8-282 | unclear | unclear | unclear | no | unclear | none |
| DexHand | 300 | 2022 | yes | no | yes | none |
| Franka Hand | unclear | unclear | no | yes | yes | franka_emika_panda |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | unclear | unclear | no | no | unclear | none |
| LEAP Hand | 2000 [conflict] | 2023 | yes | yes | yes | leap_hand |
| ORCA Hand | unclear | unclear | yes | no | yes | none |
| Ability Hand | unclear | unclear | no | no | yes | none |
| Robotiq 2F-85 | 5825 | 2026 | no | yes | yes | robotiq_2f85; robotiq_2f85_v4 |
| RUKA | 1300 [conflict] | 2025 | yes | no | unclear | none |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | unclear | unclear | unclear | no | unclear | none |
| Shadow DEX-EE | unclear | unclear | no | yes | unclear | shadow_dexee |
| Shadow Dexterous Hand (E series) | unclear | unclear | no | yes | unclear | shadow_hand |
| Sharpa Wave | 50000 | 2026 | partial | yes | yes | sharpa_wave |
| Aero Hand Open | 314 [conflict] | 2025 | yes | yes | yes | tetheria_aero_hand_open |
| Wonik Allegro Hand (V4) | unclear | unclear | no | yes | unclear | wonik_allegro |

## Coverage

- **Total cells scored:** 360 (15 hands x 24 non-identifier columns; `hand_name`, `manufacturer`, `primary_citation`, `spec_source_keys`, and `notes` are excluded as identifiers/provenance, not data points).
- **`unclear` cells:** 98 (27.2%).
- **Per-column coverage, worst first** (cells recorded as `unclear`, including `unclear`-prefixed conflict notes):

| Column | Unclear | Total | % unclear |
|---|---|---|---|
| `repeatability_mm` | 12 | 15 | 80.0% |
| `backdrivable` | 12 | 15 | 80.0% |
| `control_freq_hz` | 9 | 15 | 60.0% |
| `price_usd` | 9 | 15 | 60.0% |
| `price_year` | 9 | 15 | 60.0% |
| `fingertip_force_n` | 8 | 15 | 53.3% |
| `joint_torque_sensing` | 8 | 15 | 53.3% |
| `sim_model_urdf` | 7 | 15 | 46.7% |
| `year_introduced` | 6 | 15 | 40.0% |
| `payload_kg` | 6 | 15 | 40.0% |
| `tactile_taxels` | 6 | 15 | 40.0% |
| `open_cad_bom` | 2 | 15 | 13.3% |
| `mass_g` | 2 | 15 | 13.3% |
| `actuation` | 2 | 15 | 13.3% |

- **Fully covered columns** (0% unclear): `hand_class`, `n_dof`, `n_doa`, `n_fingers`, `comms`, `tactile_present`, `tactile_type`, `tactile_coverage`, `sim_model_mjcf`, `menagerie_dir`.

The three worst-covered columns are `repeatability_mm` and `backdrivable` (both 80%
`unclear`), followed by `control_freq_hz`, `price_usd`, and `price_year` (all tied at
60% `unclear`). In plain language: **12 of 15 hands do not publish a repeatability
figure, and 12 of 15 do not state whether the hand is backdrivable** -- both are
first-order inputs for contact-rich RL policies and neither is reliably in vendor
literature. Pricing is a close third: 9 of 15 hands have no single confirmed
(price, year) pair, usually because the vendor is quote-only or because the only figures
found were third-party estimates that this merge was instructed not to record.

## Conflicts

### Headline finding: "DoF" is not a well-defined column across the hand literature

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
| Wonik Allegro Hand | mass_g | 1,080 g -- vendor V4 page + Wevolver (`wonik-2026-v4productpage`, `wevolver-2026-allegrospec`) | 900 g -- competing survey #2 (`lin-2025-iopreview`), possibly an older generation |
| Wonik Allegro Hand | max joint torque | 0.70 Nm -- official V4 page (`wonik-2026-v4productpage`) | 0.17 Nm -- Wevolver, hand version unspecified (`wevolver-2026-allegrospec`) |
| Aero Hand Open (TetherIA) | price_usd | $314, kit/base price, 2025 (`cryptobriefing-2026-tetheria-aero-hand`) | $720, "Assembled" SKU, no year stated (`tetheria-2026-shop-aero-hand-open`) -- likely kit vs. assembled, not reconciled |

Full detail for every row above -- including which value each hand's CSV cell records as
primary -- is in the `notes` column of `hands.csv` and in the corresponding
`_raw/<slug>.md` stub's `## Conflicts noted` section.
