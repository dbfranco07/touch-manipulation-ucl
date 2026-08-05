# Competing surveys - coverage and omissions

**Week 1 deliverable.** Tier-2 deep-read each of these and fill in the table. The
output is the paragraph in our introduction that says what everyone else did and what
they left out. If we cannot write that paragraph honestly, we do not have a paper.

## The list

Starting set found in initial scoping. Add any survey found during week-2 corpus
assembly - and if a *new* one appears that already does the reproducibility audit,
raise it immediately rather than quietly hoping nobody notices.

| # | Survey | Year | Link |
|---|--------|------|------|
| 1 | Towards Robotic Dexterous Hand Intelligence: A Survey | 2026 | https://arxiv.org/html/2605.13925 |
| 2 | A comprehensive review of dexterous robotic hands: design, implementation, and evaluation (Bioinspir. Biomim.) | 2025 | https://iopscience.iop.org/article/10.1088/1748-3190/ade7e1 |
| 3 | Tactile Sensing for Dexterous Robot Hand Manipulation: A Comprehensive Survey (Um et al.) | 2025 | https://github.com/terryum/survey-robot-hand-tactile-sensor |
| 4 | Dexterous Manipulation through Imitation Learning: A Survey | 2025 | https://arxiv.org/pdf/2504.03515 |
| 5 | A review of adaptive intelligence in tactile sensing robotic hands for human centered dexterous control | 2025 | https://www.researchgate.net/publication/405424485 |
| 6 | A Benchmark of Dexterity for Anthropomorphic Robotic Hands (POMDAR) | 2026 | https://arxiv.org/abs/2604.09294 |
| 7 | DexVerse: A Modular Benchmark for Multi-Task, Multi-Embodiment Dexterous Manipulation | 2026 | https://arxiv.org/html/2607.08751v1 |

Note that #6 and #7 are benchmarks rather than surveys, but they are the closest
existing work to our reproducibility claim and are therefore the most dangerous to us.
Read those two **first**.

## Coverage table - fill this in

For each survey, mark each dimension: `full` / `partial` / `absent`.

| Dimension | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Hand taxonomy (DoF, transmission, actuation) | | | | | | | |
| Tactile / sensing taxonomy | | | | | | | |
| Learning method taxonomy | | | | | | | |
| **Explicit hardware-requirement -> method mapping** | | | | | | | |
| **Per-paper open code / CAD / data coding** | | | | | | | |
| **Independent replication tracked** | | | | | | | |
| **Platform cost recorded** | | | | | | | |
| **Sim model availability / fidelity assessed** | | | | | | | |
| Systematic protocol (criteria, 2 coders, agreement) | | | | | | | |
| Corpus size (n) | | | | | | | |

The four bolded rows are our claimed contributions. If any survey scores `full` on
all four, the axis is dead and we pivot in week 1 - which is exactly why this gate
comes before any corpus work.

## Per-survey notes

### 1. Towards Robotic Dexterous Hand Intelligence
- Scope:
- Corpus size / selection method:
- Strongest section:
- Explicit omissions (usually stated in their own "future work"):
- Does it threaten our axis?

### 2. Comprehensive review of dexterous robotic hands (IOP)
- Scope:
- Corpus size / selection method:
- Strongest section:
- Explicit omissions:
- Does it threaten our axis?

### 3. Tactile Sensing for Dexterous Robot Hand Manipulation
- Scope:
- Corpus size / selection method:
- Strongest section:
- Explicit omissions:
- Does it threaten our axis?

### 4. Dexterous Manipulation through Imitation Learning
- Scope:
- Corpus size / selection method:
- Strongest section:
- Explicit omissions:
- Does it threaten our axis?  (This one discusses reproducibility explicitly - read
  carefully and quote it. If it names the problem without measuring it, that is our
  opening and we should cite it as motivation.)

### 5. Adaptive intelligence in tactile sensing robotic hands
- Scope:
- Corpus size / selection method:
- Strongest section:
- Explicit omissions:
- Does it threaten our axis?

### 6. POMDAR benchmark
- What it standardizes:
- What it does *not* cover:
- Can we use their task taxonomy as our "capability" axis rather than inventing one?

### 7. DexVerse
- What it standardizes:
- Simulation-only or real hardware?
- Overlap with our sim-fidelity section:
