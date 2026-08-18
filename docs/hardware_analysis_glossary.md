# `hardware_analysis.csv` Glossary

This is the lookup reference for every column in `docs/hardware_analysis.csv`. It
also documents how the corpus itself was built, so the CSV is self-describing for
anyone who didn't see the research process that produced it.

## Corpus construction

`hardware_analysis.csv` combines three sources:

1. **`paper_link_handname.csv`** — 129 manipulation-research papers, each tagged
   with the hand it used.
2. **`manufacturer_hands.csv`** — 94 named commercial/research hand systems with
   their manufacturer/institution.
3. **`_new_hand.csv`** — hands found via web search of recent (2023-2026)
   dexterous-hand survey papers that weren't in the two CSVs above (not yet
   researched into `hardware_analysis.csv` — that's a follow-up pass).

Names from the first two sources were deduplicated into canonical hand identities
(e.g. every paper that used "Allegro Hand" collapses to one row; "Barrett Hand",
"Barrett Hand BH-280", and "Barrett Hand BH8-282" are kept as three separate rows
since they're distinct models). Rows originally labeled just `"Custom Hand"` (a
one-off hand built for a single paper, no separate commercial/public identity) were
individually researched and renamed `Custom Hand - {Author(s)} ({ShortTag})`, e.g.
`Custom Hand - Bao et al. (Neuromorphic Origami Hand)`, using the paper's own
authors as the stable identifier. Where a `"Custom Hand (X)"` entry turned out to
already have a real public name in `manufacturer_hands.csv` (e.g. "Custom Hand
(EyeSight Hand)" → **EyeSight Hand**), it was merged into that named row instead of
kept as a custom one.

**132 total rows**: ~90 named/commercial systems + ~42 individually-researched
custom research hands.

## Normalization rules

- **Y/N fields** use exactly `Y` or `N` — never `Yes`/`No`/`1`/`0`/`True`.
- **Numeric fields** are plain unit-stripped numbers; the unit lives only in the
  column name (e.g. `Weight_g` is grams, `Max_Force_N` is newtons). No ranges — a
  single representative number was chosen and any range/uncertainty noted in
  `Comment`.
- **Blank ≠ zero ≠ "unknown"**: a blank cell means the value could not be verified
  from an accessible source. It is left truly empty (reads as `NaN` in pandas), not
  filled with `N/A`, `0`, or a guess. Many custom research hands have several blank
  cells because their source paper is paywalled and only the abstract was
  reachable — see each row's `Comment` for how much of the paper was accessible.
- Every value that required unit conversion, interpretation, or estimation carries a
  one-line explanation in `Comment`.

## Column reference

| Column | Meaning |
|---|---|
| `HandName` | Canonical hand identity (see naming convention above). |
| `Manufacturer_Institution` | Company, university, or lab that built it. |
| `Link` | Best public URL — product page, project page, or source paper. |
| `Year_Released` | 4-digit year of first publication or product release. |
| `Number_of_Fingers` | Integer finger count, thumb included. |
| `DoF` | Total degrees of freedom of the hand. |
| `Number_of_Actuators` | Total motors/actuators (can be less than DoF if underactuated). |
| `Actuation` | How joints are driven — see vocabulary below. |
| `Mechanism` | How motion is coupled across joints/fingers — see vocabulary below. |
| `Application` | Intended use domain(s), semicolon-separated if more than one apply. |
| `Max_Force_N` | Fingertip or grasp force in newtons only. If the source reported torque (Nm) instead, this is left blank and the raw torque figure is in `Comment` — torque was never guess-converted to a force. |
| `Prosthesis` | `Y`/`N` — is this a prosthetic hand. |
| `Palm` | Palm design — see vocabulary below. |
| `Reposition_Opposition` | `Y`/`N` — can the thumb reposition/oppose the fingers. |
| `Abduction_Adduction` | `Y`/`N` — can fingers spread side-to-side. |
| `Flexion` | `Y`/`N` — can fingers curl (true for almost every hand with fingers). |
| `Position_Control` | `Y`/`N` — controller supports joint position control. |
| `Velocity_Control` | `Y`/`N` — controller supports joint velocity control. |
| `Force_Control` | `Y`/`N` — controller supports force/torque control. |
| `Current_Control` | `Y`/`N` — controller supports motor current control. |
| `Discrete_Continuous` | `Discrete` (fixed preset grasp poses) or `Continuous` (arbitrary joint trajectories). |
| `Active_Passive_Control` | Whether grasp adaptation comes from active control, passive mechanical compliance, or both — see vocabulary below. |
| `Tactile_Sensors` | `Y`/`N` — does the hand have any tactile sensing. |
| `Tactile_Layer` | Tactile sensing technology, if any — see vocabulary below. |
| `Num_Joints` | Total joint count (can exceed DoF in underactuated designs where multiple joints share one actuator). |
| `Backdrivability` | Can external forces move the joints back through the transmission — `Y`/`N`/`Partial`. |
| `Cycle_Life` | Rated/tested open-close cycle count before failure/maintenance. Rarely published — expect this column to be mostly blank. |
| `Weight_g` | Hand weight in grams. |
| `Price_USD` | List/unit price in USD. If sourced in another currency, the conversion and original figure are noted in `Comment`. |
| `Availability` | Commercial/research/open-source/discontinued status — see vocabulary below. |
| `Comment` | Free text: sources cited, unit conversions, estimates flagged, and — for custom research hands — how much of the source paper was accessible (`full text` / `preprint found` / `abstract only` / `title only`). |

## Controlled vocabularies

**`Actuation`**
- `Tendon-driven` — cables/tendons route actuator force to the joints (remote actuation).
- `Linkage` — rigid link mechanisms transmit actuator force.
- `Direct-drive` — motor sits at the joint and drives it directly, no transmission.
- `Pneumatic` — air pressure drives motion (e.g. soft robotics, bellows, PneuNets).
- `Hydraulic` — liquid pressure drives motion.
- `Motor-Gear` — a geared motor at or near the joint (distinct from pure direct-drive when there's a gearbox).
- `Hybrid` — genuinely mixes more than one of the above; explained in `Comment`.

**`Mechanism`**
- `Underactuated` — fewer actuators than DoF; remaining motion is coupled mechanically (springs, linkages, tendons) rather than independently driven.
- `Fully-actuated` — one actuator per DoF, independently controllable.
- `Synergy-based` — motion is driven through a reduced set of coordinated "synergy" combinations (inspired by human hand postural synergies), rather than raw per-joint or per-DoF control.
- `Variable-stiffness` — mechanism includes deliberately adjustable joint/finger compliance.

**`Palm`**
- `Fixed` — rigid, non-articulated palm.
- `Articulated` — palm itself has actuated DoF (e.g. can arch or fold).
- `Passive-adaptive` — palm shape passively conforms to objects (soft/compliant palm), not actuated.
- `None` — no distinct palm structure (e.g. a simple parallel-jaw gripper).

**`Active_Passive_Control`**
- `Active` — grasp adaptation/compliance comes entirely from closed-loop control.
- `Passive` — grasp adaptation comes from mechanical compliance (springs, soft materials, underactuation) with no active control loop for it.
- `Hybrid` — combines both.

**`Tactile_Layer`** (only meaningful when `Tactile_Sensors` = `Y`; `None` when `N`)
- `Resistive` — piezoresistive/force-sensing-resistor style sensing.
- `Capacitive` — capacitive pressure/proximity sensing.
- `Optical` — camera-based sensing of surface deformation (e.g. GelSight-style vision-tactile sensors).
- `Magnetic` — sensing via magnetic field displacement (e.g. embedded magnets + Hall-effect sensors).
- `Barometric` — air-pressure-based sensing (e.g. fluid/air-filled sensing pads).
- `Vision-based-internal` — camera(s) internal to the hand observing finger/contact state, distinct from external vision.
- `Piezoresistive` — resistance-change-under-strain sensing (listed separately from generic `Resistive` when the source specifically names piezoresistive material).

**`Availability`**
- `Commercial` — currently sold as a product.
- `Research-only` — built and documented for research, not sold.
- `Open-source` — design files/hardware are publicly released for anyone to build.
- `Discontinued` — was commercial or available, no longer is.

## Known limitations of this dataset

- Many custom research hands have most numeric fields blank because their source
  paper sits behind a publisher paywall (IEEE Xplore, ScienceDirect, Springer,
  Science Robotics) and only the abstract was reachable during research. This is
  expected, not a data-entry gap — see each row's `Comment`.
- A handful of rows flagged in `Comment` are not actually multi-fingered dexterous
  hands (e.g. some turned out to be conventional parallel-jaw grippers, or in one
  case a hydraulic forestry log grapple) — they were kept in the corpus for
  traceability back to their source paper but should likely be filtered out of any
  "dexterous hand" specific analysis. Filter on `Comment` text or review manually.
- `Cycle_Life` and `Price_USD` are rarely published for research hands — near-total
  blankness in these columns is a real finding about the field's reporting norms,
  not a research failure.
- `docs/_new_hand.csv` hands are **not yet** in `hardware_analysis.csv` — they were
  only identified as missing from the corpus, not yet researched into full rows.
