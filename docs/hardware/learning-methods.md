# Learning methods by hand

Hand x `method_family` matrix for the 25 hands in `hands.csv`. `method_family` values are
the coding-schema §D vocabulary: `analytic/model-based`, `RL-sim2real`, `RL-real`,
`imitation-teleop`, `imitation-human-video`, `VLA/foundation`, `hybrid`. Terms are defined
in `glossary.md`.

**Hand names are spelled exactly as in `hands.csv`** so the four aggregate docs can be
diffed against each other mechanically.

**Attribution marker:** a source key with a trailing `*` means the evidence for that cell
came from a **survey's summary** of the method (`survey-reported`), not from reading the
individual paper directly (`individual-paper`). Unmarked keys are individual-paper
evidence read directly. Where a stub cited a secondary AI-generated paper-summary service
(alphaxiv, aimodels.fyi) rather than the primary paper text for a specific numeric claim,
that is noted in the per-hand detail list below but the method-family attribution itself
still reflects the underlying paper, since the paper's existence and method are confirmed
independently (title/authors/abstract fetched directly).

**Vendor-claim marker:** a source key with a trailing `†` is a **manufacturer's own
assertion** that a method runs on its hand, with no independent paper or benchmark behind
it. These are not research evidence and must not be counted as such — see the note under
the matrix.

`—` = no evidence found for that hand x method_family cell.

## Matrix

| Hand | analytic/model-based | RL-sim2real | RL-real | imitation-teleop | imitation-human-video | VLA/foundation | hybrid |
|---|---|---|---|---|---|---|---|
| 1X NEO hand | — | — | — | 1x-2026-redwood-ai† | — | 1x-2026-redwood-ai† | — |
| Ability Hand | — | shi-2025-adaptive-grasp | — | — | — | — | — |
| Aero Hand Open | — | — | — | — | — | — | — |
| AGILINK OmniHand 3 Ultra-T | — | — | — | — | — | — | — |
| BarrettHand BH8-282 | — | — | — | — | — | — | — |
| DexHand | — | — | — | — | — | — | — |
| Figure 03 Hand | — | — | — | — | — | figure-2025-figure03-blog† | — |
| Franka Hand | — | — | — | — | — | — | — |
| Inspire Robots RH56 series (RH56DFX / RH56BFX) | tan-2026-rh56dfx-characterization | — | — | — | — | — | tan-2026-rh56dfx-characterization |
| LEAP Hand | — | shaw-2023-leap | — | shaw-2023-leap | shaw-2023-leap | — | — |
| Linker Hand L20 | — | — | — | — | — | — | — |
| ORCA Hand | — | christoph-2025-orca | — | christoph-2025-orca | christoph-2025-orca | — | — |
| Robot Era XHand1 | — | dexmachina-2025-arxiv | — | — | dexmachina-2025-arxiv | — | dexmachina-2025-arxiv |
| Robotiq 2F-85 | — | — | — | — | — | — | — |
| RUKA | — | — | zorin-2025-ruka (uncertain, see notes) | zorin-2025-ruka | — | — | — |
| Shadow DEX-EE | — | deepmind-2024-demostart | — | — | — | — | — |
| Shadow Dexterous Hand (E series) | — | andrychowicz-2018-inhand; openai-2019-rubiks | — | — | — | — | — |
| Sharpa Wave | — | — | — | — | — | — | — |
| SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH) | ruehl-2014-svh | xu-2025-svh | — | — | — | — | — |
| Tesla Optimus Gen 3 hand | — | — | — | — | — | — | — |
| Tesollo DG-5F-S (20-DoF) | — | — | — | kim-2026-contact-grounded-policy (sim-only) | — | — | — |
| Unitree Dex5-1 | — | — | — | — | — | — | — |
| Wonik Allegro Hand (V4) | — | qi-2022-hora | — | handa-2020-dexpilot; qin-2022-onehand | — | — | — |
| Wonik Allegro Hand V5 | — | — | — | — | — | — | — |
| Wuji Hand 2 | — | — | — | — | — | — | — |

### What the expansion changed

**The `VLA/foundation` column is no longer empty — but neither entry is research
evidence.** Both cells carry the `†` vendor-claim marker: Figure AI states its Helix model
was "purpose-built" for the Figure 03 hand's tactile suite, and 1X describes Redwood AI as
a vision-language transformer driving NEO's hands. Neither company has published a paper,
benchmark, or success rate tying the model to the hand. The honest reading is that
**VLA/foundation methods on dexterous hands remain unevidenced in the peer-reviewed
literature this dataset covers, and are currently visible only as marketing.** That is a
sharper claim than the previous "no hand has a VLA cell," and it survives the addition of
the three most VLA-associated hands in the field.

**Ten new hands produced two genuine research cells between them.** Only Robot Era XHand1
(`dexmachina-2025-arxiv`) and Tesollo DG-5F-S (`kim-2026-contact-grounded-policy`) appear
in an individual paper at all, and the Tesollo appearance is **simulation-only** — that
paper's real-hardware runs used an Allegro V5, not the DG-5F. Seven of the ten new hands
have no coded method cell whatsoever.

This is a finding about publication lag, not about the hands. The commercial hands added
here shipped in 2025-2026; the papers that will use them have not appeared yet. It also
means the capability-requirement matrix cannot currently be built from the newest hardware
— it will be built almost entirely from Allegro, LEAP, Shadow, ORCA, and Schunk, which is
itself worth stating in the paper.

**No cell carries a `*` survey-attribution marker.** Every method-family row above traces
to a directly-fetched individual-paper source, not to a survey's second-hand summary. This
is a property of what the stubs happened to find, not a claim that no survey-reported
evidence exists elsewhere.

Robotiq 2F-85 is the one exception worth flagging even though it produced no matrix
entry: `emergentmind-2026-2f85-overview` (a secondary aggregator, `survey`-tier per
`sources.md`) lists five candidate papers using the 2F-85 (GraspFactory dataset,
Srinivas et al. 2025; a diffusion-policy transfer study, Yao et al. 2025; a "Grasp Reset
Mechanism" trial, DuFrene et al. 2024; tactile-sensor integration, Proesmans et al. 2023;
a teleoperation force-feedback dataset, Satsevich et al. 2025) but none were individually
opened and verified in the originating research pass, so none were promoted into the
matrix as a coded cell — they are leads, not rows.

## Per-hand detail

### 1X NEO hand
- **imitation-teleop †**: `1x-2026-redwood-ai`, `therobotreport-2026-redwood` — Redwood AI
  is described as trained on real-world sessions from 1X's EVE and NEO robots "including
  human teleoperation," with an "Expert Mode" in which a remote operator completes a task
  and "that session feeds directly into Redwood AI." Vendor description of a data pipeline,
  not a published evaluation.
- **VLA/foundation †**: `1x-2026-redwood-ai` — Redwood described as "a vision-language
  transformer tailored for the humanoid form factor," fusing pretrained language
  embeddings, ViT vision tokens, and proprioception embeddings (joint positions + applied
  forces) for mobile bimanual manipulation; ~160M parameters at ~5 Hz. No success rates,
  no benchmark, no paper.

### Ability Hand
- **RL-sim2real**: `shi-2025-adaptive-grasp` — "Learning Adaptive Dexterous Grasping from
  Single Demonstrations": trajectory-following reward guided by single human
  demonstrations, trained in sim, zero-shot transferred to a physical PSYONIC Ability
  Hand (90% success rate across objects).

### Aero Hand Open
- No individual-paper or survey use in a learning-method study found. The hand is
  marketed toward RL/embodied-AI research (docs site has a "Sim and RL" page), but no
  specific paper reporting results was located.

### AGILINK OmniHand 3 Ultra-T
- No evidence tying a learning method to this SKU. IEEE Spectrum
  (`spectrum-2026-agilink-contact`) describes a hybrid imitation + RL-from-human-
  intervention pipeline with balloon-animal folding and feather handling, but explicitly
  for the **sibling Ultra-M** (direct-drive), not the tendon-driven Ultra-T. Not coded
  here rather than cross-attributed within the product family.

### BarrettHand BH8-282
- No dedicated learning-method paper found and independently coded as a method_family in
  this dataset. `chen-2025-benchmarking-multiobject` evaluates a Barrett Hand on
  multi-object grasping/transfer benchmark protocols (OPO, APT) across simulated and real
  environments, compared against human performance, but the method itself is described
  only as an "unspecified benchmark grasp-selection method, not clearly RL or analytic
  from the fetched excerpt" — too ambiguous to code into a schema cell, left out of the
  matrix above rather than guessed.

### DexHand
- No academic paper uses or evaluates DexHand with any learning method. Only
  hobbyist/demo software found: an LLM (GPT-4) novelty-control demo and a MediaPipe
  hand-tracking teleoperation demo (`iotdesignshop-2024-ble`), neither reporting results
  from a coded research method.

### Figure 03 Hand
- **VLA/foundation †**: `figure-2025-figure03-blog` — Figure AI states the hand's tactile
  and vision suite was "purpose-built to bring Helix to life" and "purpose-built for
  Figure's proprietary Helix vision-language-action AI model," tying Helix's slip
  prediction and manipulation behaviour to the fingertip tactile sensors. This is a
  first-party vendor claim. No independent paper evaluating Helix policies on the Figure
  03 hand's tactile stream was found.

### Franka Hand
- Not researched as a learning-method platform in this pass — the stub covers hardware
  only. (The Franka Panda arm + Hand is one of the most common platforms in the
  manipulation-learning literature generally, but no specific paper was opened/coded
  here.)

### Inspire Robots RH56 series (RH56DFX / RH56BFX)
- **analytic/model-based**: `tan-2026-rh56dfx-characterization` — sim2real-validated
  MuJoCo model used for analytical, width-parameterized antipodal grasp planning with
  force-closure visualization on the RH56DFX.
- **hybrid**: `tan-2026-rh56dfx-characterization` — hybrid closed-loop speed-force grasp
  controller (velocity-switching: fast in free-space, slow at contact, intrinsic
  finger-force release thresholds) combining hardware-characterized force calibration
  with the analytical planner.

### LEAP Hand
- **imitation-teleop**: `shaw-2023-leap` — Manus Meta VR-glove teleoperation and Robotic
  Telekinesis-style human-to-robot retargeting, comparing LEAP Hand vs. Allegro on 10
  teleoperated tasks (paper Table IV).
- **imitation-human-video**: `shaw-2023-leap` — VideoDex behavior cloning: policy
  pretrained on Epic-Kitchens internet video, fine-tuned with ~100 teleoperated demos,
  evaluated on 7 tasks x train/test (paper Table VI).
- **RL-sim2real**: `shaw-2023-leap` — blind in-hand cube rotation: GRU policy trained
  with PPO + BPTT in Isaac Gym, transferred zero-shot to the real LEAP Hand (Sec. VI-D).

### Linker Hand L20
- No paper found running any learning method on a Linker Hand SKU. The vendor publishes an
  RL simulation workspace (`linker-bot-2026-github-sim`, "Bimanual RL simulation workspace
  ... paired with Linkerhand L6/O6/L25/L30"), which implies in-house RL tooling exists —
  but a code repository is not a reported result, and the repo does not list the L20 among
  supported hands. Not coded.

### ORCA Hand
- **imitation-teleop**: `christoph-2025-orca` — teleoperated demonstrations for pen
  writing, jar opening, liquid pouring, drill use, fidget-spinner spin, cube stacking,
  plush-toy grasping.
- **imitation-human-video / imitation-teleop**: `christoph-2025-orca` — self-resetting
  imitation-learning policy (robotic diffusion transformer) run continuously for 7+ hours
  (~2,000 grasping/pick-and-place cycles).
- **RL-sim2real**: `christoph-2025-orca` — zero-shot sim-to-real in-hand ball
  reorientation; 4,096 simulated ORCA hands trained in parallel with an advantage
  actor-critic (A2C) policy and domain randomization, transferred to the real hand.

### Robot Era XHand1
- **hybrid (RL-sim2real + imitation-human-video)**: `dexmachina-2025-arxiv` — DexMachina
  trains a curriculum-based RL algorithm using a "virtual object controller" whose
  influence decays over training, guided by both task reward and motion-imitation
  auxiliary rewards derived from kinematic retargeting of human hand-object demonstrations
  (ARCTIC dataset clips). XHand is one of six embodiments benchmarked, alongside Allegro,
  Inspire, Schunk, and Ability — making this paper a rare direct cross-hand comparison
  under one method, and worth a Tier-2 deep read for the capability matrix.
- Attribution note: this is **external research using the hand**, not Robot Era's own
  published training method.

### Robotiq 2F-85
- No individually-verified learning-method paper coded (see the Matrix section note
  above re: `emergentmind-2026-2f85-overview`'s uncoded leads).

### RUKA
- **imitation-teleop**: `zorin-2025-ruka` — joint-to-actuator and fingertip-to-actuator
  mapping learned from MANUS-glove motion-capture data (LSTM+MLP) to control the
  tendon-driven, encoderless hand; used for teleoperation via MANUS gloves and Oculus
  headsets.
- **RL-real / imitation-teleop (uncertain)**: `zorin-2025-ruka` — autonomous policy
  learning demonstrated on cube flipping (80% success) and bread pick-and-drop (60%
  success), per an AlphaXiv secondary summary of the paper; the exact method (RL vs.
  imitation) was not confirmed from directly-fetched primary paper text, so this cell is
  recorded as ambiguous rather than assigned confidently to one family.

### Shadow DEX-EE
- **RL-sim2real**: `deepmind-2024-demostart` — DemoStart: demonstration-led
  auto-curriculum RL trained in MuJoCo simulation with domain randomization, zero-shot
  transferred to the physical DEX-EE hand; policy operates from RGB images (4 cameras) +
  proprioception at 20 Hz with a 1 kHz low-level joint controller. Notably, no tactile
  channels were used despite the hand's tactile sensors being available.

### Shadow Dexterous Hand (E series)
- **RL-sim2real**: `andrychowicz-2018-inhand` — "Learning Dexterous In-Hand
  Manipulation": block/octagonal-prism in-hand reorientation, PPO in MuJoCo with domain
  randomization, transferred to the physical Shadow Hand; policy runs at ~12 Hz
  high-level / ~1 kHz low-level joint PD.
- **RL-sim2real**: `openai-2019-rubiks` — "Solving Rubik's Cube with a Robot Hand":
  Automatic Domain Randomization (ADR) + PPO, MuJoCo physics + ORRB/Unity3D rendering,
  sim-to-real transfer to a modified Shadow E3M5R hand; PhaseSpace motion capture for
  fingertip tracking, 3 Basler RGB cameras for cube-face pose; 60% success on a
  15-rotation scramble, 20% on a maximally-difficult (26-rotation) scramble.

### Sharpa Wave
- No individual-paper or survey evidence of a specific learning method found — the hand
  is very new (shipped end of 2025 / early 2026).

### SVH 5-Finger Servo-Electric Gripping Hand (Schunk SVH)
- **analytic/model-based**: `ruehl-2014-svh` — systematic experimental evaluation of the
  (pre-learning) SVH hand executing 14 of 16 Cutkosky taxonomy grasp types and grasping 20
  household objects.
- **RL-sim2real**: `xu-2025-svh` — encoder trained on synthetic pointclouds to estimate
  tool-affordance states; policy trained then validated on a real Schunk SVH manipulating
  a tweezer-like tool (70.8% success rate).

### Tesla Optimus Gen 3 hand
- No individual-paper, survey, or even detailed product-page evidence of a specific
  learning or control method applied to this hand. Press describes qualitative demo
  outcomes (egg handling, laundry folding) attributed to Tesla's general Optimus AI stack,
  with no hand-specific method detail that could be coded.

### Tesollo DG-5F-S (20-DoF)
- **imitation-teleop (simulation only)**: `kim-2026-contact-grounded-policy` —
  "Contact-Grounded Policy: Dexterous Visuotactile Policy with Generative Contact
  Grounding" trains a diffusion-based visuotactile policy from VR-teleoperated
  demonstrations (Meta Quest 3 in sim; OptiTrack + instrumented glove on real hardware),
  and evaluates it in simulation on a "Tesollo DG-5F five-finger 20-DoF hand" with a UR5.
  **The paper's real-hardware experiments used an Allegro V5, not the DG-5F** — so this
  cell is evidence of a simulated embodiment, not of a physical DG-5F result, and should
  not be counted as real-hardware evidence in the reproducibility analysis.

### Unitree Dex5-1
- No paper confirmed to run a trained policy on Dex5-1 hardware. Two arXiv candidates
  surfaced and were checked directly and rejected: "Learning to Grasp Anything by Playing
  with Random Toys" (arXiv:2510.12866) never names a Dex5 hand, and the "GR-Dexter
  Technical Report" (arXiv:2512.24210) describes "a compact 21-DoF robotic hand" of
  unstated manufacturer, which does not match Dex5-1's 20 DoF. Neither cited.

### Wonik Allegro Hand (V4)
- **RL-sim2real**: `qi-2022-hora` — HORA: PPO-trained cylinder-rotation policy with an
  online adaptation module (from proprioception history only, no tactile), trained
  entirely in simulation, zero-shot deployed to a real Allegro Hand to rotate dozens of
  novel objects around the z-axis.
- **imitation-teleop**: `handa-2020-dexpilot` — DexPilot: vision-based teleoperation (no
  gloves/wearables — RGB-D fingertip tracking) generating demonstrations on an Allegro
  Hand + 4x SynTouch BioTac fingertip sensors, used to train sensorimotor control
  policies via imitation learning; hand control at 30 Hz, arm RMP control at 200 Hz.
- **imitation-teleop**: `qin-2022-onehand` — "From One Hand to Multiple Hands":
  single-iPad-camera (no VR/gloves) teleoperation at 25 fps generating demonstrations on
  an Allegro Hand mounted on an XArm-6; PD position control for fingers, 6-DoF velocity
  control for the arm; proprioception + RGB-D object pose only, no tactile.
- **Version caution:** none of these three papers can be assumed to have used a V4
  specifically. All predate or coincide with the V4/V5 split and most simply say "Allegro
  Hand." See the third headline finding in `hardware-comparison.md`.

### Wonik Allegro Hand V5
- No paper found that explicitly states use of an Allegro Hand **V5** of any SKU. Wonik's
  own newsroom claims V5 Plus-related research was "accepted to RSS 2026" and "recognized
  at CVPR 2026," but no title, author, or arXiv ID could be recovered to verify the claim
  or determine which V5 SKU it used — so nothing is cited rather than guessed.
- Note that `kim-2026-contact-grounded-policy` (see Tesollo above) reports its
  real-hardware runs on "an Allegro V5" without a suffix, which per the V5/V5-Plus/V5-Sense
  ambiguity cannot be assigned to this row's 3-finger SKU. Left uncoded deliberately.

### Wuji Hand 2
- A vendor GitHub repository, `wuji-technology/wuji-mjlab`, is titled "Wuji Hand in-hand
  reorientation RL with sim-to-real deployment, built on mjlab." The repo's title asserts
  RL-sim2real work, but its contents and results were not fetched or verified, the source
  is `Verified: no`, and a repository title is not a reported result. **Not coded into the
  matrix** — recorded here as a lead worth chasing before the corpus sweep.
