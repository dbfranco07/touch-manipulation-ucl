# Inclusion criteria

**Freeze this at the end of week 2, before Tier-1 coding starts.** Changing criteria
mid-coding invalidates the corpus and is the single easiest way to lose the systematic
-review defense. If a change is genuinely necessary, re-screen everything already coded
and say so in the paper.

## Draft v1 - revise during the week-2 pilot

### Include if ALL of:

1. **Platform.** Uses a multi-fingered hand or gripper as the end effector, either
   real or simulated. Two-finger parallel grippers are included *only* when the paper's
   contribution is about contact/tactile-driven manipulation rather than pick-and-place
   (this is deliberate - it lets us answer the "how far does a cheap gripper get you"
   question in gap candidate #1).
2. **Task.** Demonstrates manipulation, grasping, or in-hand reorientation. Pure
   perception papers (e.g. tactile material classification with no manipulation) are
   out; tactile perception *in service of* a manipulation policy is in.
3. **Venue.** Peer-reviewed, or an arXiv preprint with >= 10 citations, or an arXiv
   preprint from 2026 (too recent for citations to have accrued).
4. **Year.** 2019-2026 inclusive. Rationale: 2019 is roughly when learning-based
   in-hand manipulation became the dominant paradigm. Earlier work enters only through
   the hardware-history section, which is narrative and not coded.
5. **Language.** English.

### Exclude if ANY of:

- Prosthetics or orthotics with no robot-autonomy component (different design
  constraints entirely - human intent, cosmesis, weight limits - and including them
  would blur the capability matrix).
- Teleoperation papers where the human is in the loop for the whole task and no
  autonomous policy is learned or executed. Teleop used purely for *data collection*
  is included.
- Survey/review papers. These go in `competing-surveys.md`, not the corpus.
- Workshop abstracts and extended abstracts under 4 pages.
- Papers whose only hand is a simulated hand with no named real counterpart AND no
  released model (we cannot code hardware properties for these).

### Borderline cases - decide once, record here

Log every judgement call as it comes up so the three of us stay consistent:

| Paper | Situation | Decision | Decided by |
|---|---|---|---|
| | | | |

## Corpus assembly sources

1. Bibliographies of the seven papers in `competing-surveys.md` (highest yield, do first)
2. Venue sweeps 2019-2026: RSS, CoRL, ICRA, IROS, RA-L, T-RO, Science Robotics
3. Forward citations of the open-hand platform papers (LEAP, ORCA, RUKA, Allegro,
   Shadow) - this is how we find the replication attempts, which is the hardest
   column to fill
4. Forward citations of DIGIT / GelSight / GelSight-family sensor papers

Target: ~400 candidates -> ~180-220 included after Tier-0 screening.

## Screening protocol

**Tier 0 (<= 2 min/paper):** title + abstract + figure 1 against the criteria above.
One coder. Mark `include` / `exclude` / `unsure`. Everything marked `unsure` gets a
second opinion - do not resolve these alone.

Record the exclusion reason for every excluded paper. The PRISMA-style flow diagram
(candidates -> screened -> included) is cheap to produce if the reasons are logged as
you go, and expensive to reconstruct afterwards. Reviewers of systematic reviews look
for it.
