# Tasks

## Done

- [x] Create a uv environment
- [x] Install mujoco using pip package
- [x] Clone mujoco_menagerie to get model
- [x] Install robosuite
- [x] Explore the installed tools (`sample/panda_pick_cube.py`)

## Survey: 8-week schedule

Full reasoning in the plan file; the short version is that we are writing a
**systematic review with coded evidence**, not another narrative taxonomy, on the
axis of *hardware-algorithm co-dependency and reproducibility*. See
`docs/survey/README.md`.

Three people. One adviser deliverable per week. Roles:
- **H** owns hardware/actuation, **S** owns sensing/tactile, **L** owns learning/policy.
- Everyone Tier-1 codes a *random* third of the corpus, not their own section.

### Week 1 - positioning (the gate that matters)
- [ ] Tier-2 deep-read the competing surveys listed in `docs/survey/competing-surveys.md`
- [ ] Fill in the coverage/omission table for each one
- [ ] Confirm nobody has already done the reproducibility audit (kills the axis if they have)
- [ ] Draft inclusion criteria (`docs/survey/inclusion-criteria.md`)
- [ ] Draft coding schema v1 (`docs/survey/coding-schema.md`)
- [ ] **Deliverable:** positioning one-pager - gap table + our claimed axis

### Week 2 - corpus + schema calibration
- [ ] Assemble ~400 candidates from the survey bibliographies + venue sweeps
      (RSS/CoRL/ICRA/IROS/RA-L/T-RO/Science Robotics, 2019-2026)
- [ ] Tier-0 screen down to ~180-220 included
- [ ] All three pilot-code the *same* 20 papers, independently
- [ ] Measure disagreement per column; revise ambiguous columns
- [ ] **Deliverable:** corpus stats + schema v2 + inter-rater agreement number

### Week 3 - coding
- [ ] Tier-1 code ~70 papers/person
- [ ] **Deliverable:** progress + first emerging patterns
- [ ] **Checkpoint:** if behind, cut the corpus. Do not extend the timeline.

### Week 4 - coding finishes
- [ ] Finish Tier-1 coding
- [ ] Tier-2 deep reads in parallel (~20-25 papers total)
- [ ] **Deliverable:** completed coded database

### Week 5 - analysis
- [x] Per-hand hardware reference with citations (`docs/hardware/`) - 15 hands, cite-or-
      `unclear`, 27% of cells `unclear`. Feeds the frontier plot and the datasheet audit.
- [x] Expanded to **25 hands** (2026-08-06): +10 recent/SotA hands, new `availability`
      column, `glossary.md` added. 28.0% of cells `unclear` (175/625). Headline: the
      three `humanoid-integrated` hands (Optimus Gen 3, Figure 03, NEO) are **52%
      `unclear`** vs ~24% for purchasable and open-source hands.
- [ ] Add `n_dof` tie-break rule to `docs/survey/coding-schema.md` §B **before** Tier-1
      coding - see the headline section of `docs/hardware/hardware-comparison.md`.
      Now needs **three** clauses, not one: (a) joints-before-coupling vs independent
      actuators; (b) the wrist is not part of the hand (AGILINK, 1X, and Tesla each bundle
      it differently); (c) `n_doa > n_dof` is legal - the Tesla row is overactuated, not a
      data-entry error
- [ ] **Fix before the sim-fidelity audit runs:** `mujoco_menagerie/wonik_allegro` is
      titled "Allegro Hand V3 Description (MJCF)" - it is **not** V4. The Allegro row in
      `sim_fidelity.csv` is comparing V4 datasheet specs against a V3 model, so any
      discrepancy it reports is currently uninterpretable
- [ ] Decide how the cost-capability frontier handles `availability` -
      `humanoid-integrated` hands have no price and cannot be plotted; the recommendation
      in `hardware-comparison.md` is to plot the 22 priced/purchasable hands and report
      the other three as a measured exclusion
- [ ] Add `sharpa_wave` to `MODELS` in `sample/audit_hand_models.py` and regenerate
      `sim_fidelity.csv` + the table in `docs/survey/README.md` together
- [x] LEAP Hand sim experiments (`docs/experiments/leap/`) - E0-E4, sim-only, no training.
      Turns the three static XML observations in `docs/survey/README.md` into measured
      numbers. Headlines: the menagerie LEAP model commands up to **3.14x** the XC330
      stall torque (10/16 joints) and *ejects* the cube where the torque-limited model
      holds it at 22.2 N; an invented tactile model swings the sensed force **5.4x**
      (37-201 N) against a fixed 61.4 N of true contact, with overlapping pads
      double-counting up to 2.5x; LEAP's real control rate is **20 Hz**, published only
      in a training config, so `control_freq_hz` in `hands.csv` can move off `unclear`
- [ ] Act on the three schema changes E4 recommends **before** Tier-1 coding:
      split `code_released` into `artifacts_released` + `dependency_obtainable` (Isaac
      Gym Preview 4 is discontinued and every Isaac-Gym-trained paper inherits that),
      add `sensor_model_released`, and separate "evaluable" from "replicable"
- [ ] Add the XC330-M288-T stall torque (0.93 N.m @ 5.0 V) to `hands.csv` under the
      already-registered `robotis-2026-xc330-datasheet` key - currently absent
- [ ] Drop the "LEAP contact parameters are untuned" line from the survey draft. It is
      true of other menagerie hands but **not** LEAP (friction .2/.5, solref 0.0001 1);
      `sim_fidelity.csv` already records `geoms_default_friction=0` for it
- [ ] Capability-requirement matrix (method family x hardware property)
- [ ] Reproducibility numbers
- [ ] Cost-capability frontier plot
- [ ] MuJoCo model fidelity audit (`uv run sample/audit_hand_models.py`), compared
      against manufacturer datasheets
- [ ] **Deliverable:** draft figures + headline numbers

### Week 6 - writing
- [ ] Sections drafted in parallel by owner
- [ ] **Deliverable:** full rough draft

### Week 7 - revision
- [ ] Tighten every claim to what the coded data actually supports
- [ ] Internal review
- [ ] **Deliverable:** near-final draft

### Week 8 - submission
- [ ] Adviser revisions
- [ ] arXiv preprint
- [ ] Journal submission (IEEE Access or Frontiers in Robotics and AI)
- [ ] **Deliverable:** submitted paper + procurement memo + ranked thesis-gap shortlist

## Weekly adviser report format

Three slides, every week:
1. What the data says now
2. What changed since last week
3. What decision is needed from the adviser

Do not report "papers read this week" as the headline metric - it rewards volume
over synthesis.
