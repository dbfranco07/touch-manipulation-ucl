# Hardware Analysis: Results Summary

Summary of `docs/hardware_analysis.ipynb`, which analyzes `hardware_analysis.csv`
— 132 dexterous robot hands (90 named/commercial systems + 42 individually
researched custom research hands) drawn from `paper_link_handname.csv` and
`manufacturer_hands.csv`. Column definitions and normalization rules are in
`hardware_analysis_glossary.md`.

**Scope note (carried over from the notebook):** this dataset covers *hardware*
specs only (DoF, actuation, sensing, control modes, weight, price, etc.). It does
**not** capture behavioral/software properties of manipulation papers —
tactile-utilization depth, modality count/fusion, learning paradigm,
generalization, or skill repertoire. Read the per-section insights below with
that boundary in mind.

---

## 1. Data completeness

Identity/classification fields (`Availability`, `HandName`, `Comment`,
`Prosthesis`, `Application`, `Tactile_Sensors`, `Flexion`,
`Active_Passive_Control`, `Discrete_Continuous`, `Mechanism`, `Actuation`) are
90–100% populated. Quantitative performance fields collapse fast:
`Cycle_Life` (1.5%), `Price_USD` (9.8%), `Max_Force_N` (26.5%), `Tactile_Layer`
(27.3%), and `Weight_g` (30.3%) are almost entirely blank across the corpus.

**Insight:** the field reports *what a hand is* far more reliably than *how it
performs*. Force, weight, cycle life, and price — the numbers you'd need to
actually compare two hands — are missing for 70–98% of entries. This is a
reporting-culture gap, not a data-collection failure on our part.

## 2. Distribution of Fingers, DoF, and Actuators

Median is 5 fingers, 8 DoF, 4 actuators, but spread is wide (DoF ranges 1–27,
actuators 1–40). Sample sizes shrink fast for these numeric fields (n=116, 83,
81 respectively out of 132), consistent with the completeness gap above.

**Insight:** there's no dominant "standard" hand — dexterous hands span from
near-gripper simplicity (1 DoF) to highly articulated systems (27 DoF), with
underactuation common (median actuators, 4, is well below median DoF, 8).

## 3. Actuation type vs. Mechanism

Tendon-driven + underactuated is the largest single cell (37 hands), followed
by motor-gear + underactuated (24) and motor-gear + fully-actuated (20).
Synergy-based mechanisms appear almost exclusively with tendon-driven (5) or
pneumatic (3) actuation.

**Insight:** underactuation dominates regardless of actuation technology —
tendon-driven and motor-gear underactuated designs together account for 61 of
the 132 hands. This reflects the field's long-standing preference for
mechanically simplifying control rather than paying for full per-joint
actuation.

## 4. Tactile sensing by application domain

Tactile sensing presence: Humanoid 68.4%, Prosthetic 44.0%, Research 34.6%,
Teleoperation 33.3%, Industrial 21.1%. Where present, piezoresistive dominates
prosthetic (9/13 sensored rows) and research (18/29) hands; optical
(camera-based, e.g. GelSight-style) sensing is concentrated in humanoid (2) and
research (3) hands.

**Insight:** tactile sensing tracks the closeness of the target task to
unstructured, contact-rich interaction — humanoids (open-world manipulation)
lead adoption, industrial hands (structured pick-and-place) lag. Optical
tactile sensing, the modality most associated with rich learned tactile
representations, is still rare and concentrated in research/humanoid contexts,
not yet mainstream.

## 5. Prosthetic vs. non-prosthetic hands

Non-prosthetic hands have higher median DoF (9.5 vs. 6.0) and are almost twice
as heavy (median 980g vs. 541g), but lower median max force (44.55N vs. 80N).
Non-prosthetic hands support force control more often (35.1% vs. 23.8%) but
current control is nearly absent in both groups (2.7% vs. 0%).

**Insight:** prosthetic hands trade DoF and weight for compactness and grip
strength (higher force output despite fewer actuators/lighter build) — a
plausible consequence of wearability constraints. Current control being nearly
unreported across both groups suggests low-level torque/current-based control
is rarely exposed or published, even though it underlies most modern
learning-based force-aware policies.

## 6. Backdrivability and control-mode prevalence overall

Position control is the most commonly supported mode; force and current control
are comparatively rare (consistent with section 5's finding).
Backdrivability data is sparse (only ~51% of rows populated) but skews toward
either fully backdrivable or fully non-backdrivable, with partial
backdrivability least common.

**Insight:** the control-mode stack most hands expose (position-first, force
and current control rare) is a mismatch with the direction of learning-based
tactile/force-aware manipulation research, which typically wants torque or
current feedback for compliant control.

## 7. DoF vs. weight, DoF vs. price (exploratory)

Both scatter plots are built on small, sparse subsets (weight and price are
among the least-populated columns). No strong visual trend emerges between DoF
and weight, or DoF and price (log scale) — custom research hands (red) and
named/commercial hands (green) are interspersed rather than forming separate
clusters.

**Insight:** with this little data, no reliable claim can be made about
cost/weight scaling with complexity. The main finding here is the absence of
data itself — most research hands simply don't publish these numbers, so this
axis of comparison is currently unusable at corpus scale.

## 8. Named/commercial vs. custom research hands

Custom research hands have a higher median DoF (13 vs. 8) but lower spread
(std 6.3 vs. 8.0) and fewer fingers/actuators on median. Actuation-type
distribution is similar between the two groups (tendon-driven ~40–42% in both,
motor-gear ~29–40% in both), though custom hands show more "Hybrid" actuation
(14.3% vs. 4.9%) and some hydraulic actuation absent from named systems.

**Insight:** custom research hands aren't reinventing hardware from scratch —
their actuation strategy largely mirrors the named/commercial population. The
main way they differ is pushing DoF higher (likely optimizing for a specific
paper's manipulation task) while showing slightly more willingness to mix
actuation types (hybrid designs) to hit that task-specific requirement.

## 9. Caveats surfaced during data collection

8 rows were flagged as not being genuine multi-fingered dexterous hands (e.g.
parallel-jaw grippers used incidentally, a hydraulic forestry log grapple, a
bimanual shared-control paper without a distinct novel hand). They remain in
the corpus for traceability but should be excluded from strictly
"dexterous-hand" hardware analyses.

**Insight:** roughly 6% of the corpus needs manual filtering before any strict
dexterous-hand-only statistic is computed — worth applying before quoting
corpus-wide numbers in the survey paper.

---

## Overall insight — relating back to our research questions

This hardware-only pass **cannot** answer the "Ours" questions directly (tactile
utilization depth, modality count/fusion strategy, learning paradigm,
generalization, skill repertoire, and reporting sufficiency) — those describe
how a paper *uses* a hand, not the hand itself, and would need a separate
per-paper annotation dataset built from `paper_link_handname.csv`.

What it does offer, as scaffolding for that follow-up work:

- **It quantifies the reporting gap the field has, not just for behavior but for
  hardware itself.** If force, weight, and cycle life are unreported for
  70–98% of hands, it's a reasonable prior that behavioral properties (tactile
  utilization depth, generalization scope) will be similarly under-reported at
  the paper level — directly relevant to the question *"what fraction of papers
  report enough to be compared at all?"*. This analysis is a hardware-side
  precedent for that same question.
- **It shows tactile sensing presence already correlates with task openness**
  (humanoid > prosthetic > research > teleoperation > industrial), which is a
  hardware-side proxy for where tactile *utilization* is even hardware-possible.
  A hand without tactile sensors can't demonstrate tactile-utilization depth —
  so this table effectively pre-filters which papers/hands are even eligible to
  answer that question, and by how much (only ~1/3 to 2/3 of hands per domain
  carry the sensors needed).
- **It shows underactuation and low-DoF-vs-actuator ratios dominate the
  hardware landscape**, meaning "skill repertoire" claims in manipulation papers
  are frequently made on mechanically constrained hardware — relevant context
  when later assessing whether a reported skill repertoire is a software/learning
  achievement or a hardware ceiling effect.
- **It shows custom research hands mostly reuse standard actuation strategies**
  rather than diverging wildly, suggesting that when the per-paper annotation
  pass asks "does learning paradigm relate to skill repertoire," hardware
  novelty is unlikely to be a major confound — most custom hands sit within the
  same actuation-design space as commercial ones, varying mainly in DoF.

**Next step:** build the per-paper annotation dataset (modality count, fusion
strategy, tactile-utilization depth, learning paradigm, generalization
evidence) from `paper_link_handname.csv`, and join it to this hardware table via
`HandName` so hardware constraints (e.g. tactile sensor presence/type) can be
cross-tabulated directly against the behavioral/software questions.
