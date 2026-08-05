# Survey: hardware-algorithm co-dependency and reproducibility in dexterous hands

## Why not another taxonomy

There are already at least six overlapping reviews of dexterous robotic hands from
2025-2026 (see `competing-surveys.md`). They are all **narrative taxonomies**: hands
organized by DoF/DoA, transmission, actuation, and sensing modality. A seventh adds
nothing and will not survive review.

## The axis

> Which hardware capabilities does each class of dexterous manipulation method
> actually *require*, what does that cost, and how much of the published literature
> can anyone else reproduce?

Existing surveys put hardware and software in separate chapters. None answers: *if I
want to run diffusion-policy in-hand reorientation, what is the minimum hand spec
(backdrivability, joint torque sensing, tactile density, control bandwidth), and has
anyone outside the originating lab replicated it?*

## Three contributions that require coding papers, not describing them

1. **Capability-requirement matrix.** Rows = method families. Columns = hardware
   properties. Cells = evidence-backed requirement with the citations that establish
   it. Converts directly into a procurement spec.
2. **Reproducibility audit.** Per paper: hand, unit cost, open CAD/BOM, open code,
   open data, sim model availability, independent replication. Quantitative, and as
   far as we can tell unpublished for this subfield.
3. **Cost-capability frontier.** Demonstrated task capability vs. platform cost,
   marking open-source hands (LEAP ~$2k, ORCA ~2000 CHF w/ integrated tactile, RUKA
   ~$1.3k) against commercial (Allegro, Shadow). Answers "what does the next dollar buy."

## The defense

The predictable reviewer objection is *"this is just a table."* The answer is the
protocol, not the content: pre-registered inclusion criteria, two independent coders
per paper, reported inter-rater agreement. That is what makes it a systematic review
rather than a listicle. Do not cut corners here - it is the whole defense.

## Second job: unlock hardware

We have a Franka Emika Panda with a parallel gripper and no dexterous hand, no budget,
and no justification for an order. The survey's second output is a **procurement memo**
naming one platform, one price, and citing our own figures. Ask for a *build*
(ORCA / LEAP / RUKA are 3D-printable + Dynamixel, and mount on the Panda flange), not a
$15k+ Allegro or Shadow - a build request is far easier to get approved.

If the survey cannot justify a specific hand, the axis did not work.

## Preliminary sim-fidelity result (already suggestive)

`uv run sample/audit_hand_models.py --csv docs/survey/sim_fidelity.csv` over the
menagerie hands gives:

| model | DoF | actuators | tendons | touch sensors | underactuated |
|---|---|---|---|---|---|
| shadow_hand | 24 | 20 | 4 | 0 | yes |
| leap_hand | 16 | 16 | 0 | 0 | no |
| wonik_allegro | 16 | 16 | 0 | 0 | no |
| shadow_dexee | 12 | 12 | 0 | 0 | no |
| tetheria_aero_hand | 16 | 7 | 20 | 0 | yes |
| robotiq_2f85 | 8 | 1 | 1 | 0 | yes |
| panda_hand | 2 | 1 | 1 | 0 | yes |

Three things worth chasing:

1. **Not one of these models has a single touch sensor.** The most widely used
   open hand models in the field are blind. Any tactile policy trained in MuJoCo is
   trained against a sensor model the researcher wrote themselves, unshared and
   uncalibrated. That is a strong, checkable claim for the sensing section.
2. **LEAP and Allegro are modeled as fully actuated with zero tendons**, and LEAP's
   actuators have *unlimited* force range - so a policy can command torques the real
   Dynamixels cannot produce. Verify against the real datasheets before claiming this
   in print; that comparison is exactly the week-5 task.
3. **Contact parameters are largely untuned.** Shadow leaves all 62 geoms at default
   friction; Robotiq and the Panda hand leave everything at both default friction and
   default solref.

Treat these as leads, not results. The claim only lands once the datasheet column is
filled in by hand.

## Files

- `competing-surveys.md` - the week-1 gap table. Fill this in first.
- `inclusion-criteria.md` - what counts as in-corpus. Freeze before coding starts.
- `coding-schema.md` - the columns. Mirror these into the shared sheet.
- `sim_fidelity.csv` - generated output of the audit script
- `../../sample/audit_hand_models.py` - MuJoCo model fidelity audit
