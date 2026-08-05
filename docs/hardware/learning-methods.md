# Learning methods by hand

Hand x `method_family` matrix. `method_family` values are the coding-schema §D vocabulary:
`analytic/model-based`, `RL-sim2real`, `RL-real`, `imitation-teleop`,
`imitation-human-video`, `VLA/foundation`, `hybrid`.

**Attribution marker:** a source key with a trailing `*` means the evidence for that cell
came from a **survey's summary** of the method (`survey-reported`), not from reading the
individual paper directly (`individual-paper`). Unmarked keys are individual-paper
evidence read directly. Where a stub cited a secondary AI-generated paper-summary service
(alphaxiv, aimodels.fyi) rather than the primary paper text for a specific numeric claim,
that is noted in the per-hand detail list below but the method-family attribution itself
still reflects the underlying paper, since the paper's existence and method are confirmed
independently (title/authors/abstract fetched directly).

`—` = no evidence found for that hand x method_family cell.

## Matrix

| Hand | analytic/model-based | RL-sim2real | RL-real | imitation-teleop | imitation-human-video | VLA/foundation | hybrid |
|---|---|---|---|---|---|---|---|
| BarrettHand BH8-282 | — | — | — | — | — | — | — |
| DexHand | — | — | — | — | — | — | — |
| Franka Hand | — | — | — | — | — | — | — |
| Inspire RH56 | tan-2026-rh56dfx-characterization | — | — | — | — | — | tan-2026-rh56dfx-characterization |
| LEAP Hand | — | shaw-2023-leap | — | shaw-2023-leap | shaw-2023-leap | — | — |
| ORCA Hand | — | christoph-2025-orca | — | christoph-2025-orca | christoph-2025-orca | — | — |
| Ability Hand (PSYONIC) | — | shi-2025-adaptive-grasp | — | — | — | — | — |
| Robotiq 2F-85 | — | — | — | — | — | — | — |
| RUKA | — | — | zorin-2025-ruka (uncertain, see notes) | zorin-2025-ruka | — | — | — |
| Schunk SVH | ruehl-2014-svh | xu-2025-svh | — | — | — | — | — |
| Shadow DEX-EE | — | deepmind-2024-demostart | — | — | — | — | — |
| Shadow Dexterous Hand | — | andrychowicz-2018-inhand; openai-2019-rubiks | — | — | — | — | — |
| Sharpa Wave | — | — | — | — | — | — | — |
| Aero Hand Open (TetherIA) | — | — | — | — | — | — | — |
| Wonik Allegro Hand | — | qi-2022-hora | — | handa-2020-dexpilot; qin-2022-onehand | — | — | — |

No hand in this dataset has a source-attributed `VLA/foundation` cell. No cell in this
matrix carries a `*` attribution marker: every method-family row above traces to a
directly-fetched, individual-paper source (`individual-paper` type in `sources.md`), not
to a survey's second-hand summary. This is a property of what the 15 stubs happened to
find, not a claim that no survey-reported evidence exists elsewhere.

Robotiq 2F-85 is the one exception worth flagging even though it produced no matrix
entry: `emergentmind-2026-2f85-overview` (a secondary aggregator, `survey`-tier per
`sources.md`) lists five candidate papers using the 2F-85 (GraspFactory dataset,
Srinivas et al. 2025; a diffusion-policy transfer study, Yao et al. 2025; a "Grasp Reset
Mechanism" trial, DuFrene et al. 2024; tactile-sensor integration, Proesmans et al. 2023;
a teleoperation force-feedback dataset, Satsevich et al. 2025) but none were individually
opened and verified in the originating research pass, so none were promoted into the
matrix as a coded cell — they are leads, not rows.

## Per-hand detail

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

### Franka Hand
- Not researched as a learning-method platform in this pass — the stub covers hardware
  only. (The Franka Panda arm + Hand is one of the most common platforms in the
  manipulation-learning literature generally, but no specific paper was opened/coded
  here.)

### Inspire RH56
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

### Ability Hand (PSYONIC)
- **RL-sim2real**: `shi-2025-adaptive-grasp` — "Learning Adaptive Dexterous Grasping from
  Single Demonstrations": trajectory-following reward guided by single human
  demonstrations, trained in sim, zero-shot transferred to a physical PSYONIC Ability
  Hand (90% success rate across objects).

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

### Schunk SVH
- **analytic/model-based**: `ruehl-2014-svh` — systematic experimental evaluation of the
  (pre-learning) SVH hand executing 14 of 16 Cutkosky taxonomy grasp types and grasping 20
  household objects.
- **RL-sim2real**: `xu-2025-svh` — encoder trained on synthetic pointclouds to estimate
  tool-affordance states; policy trained then validated on a real Schunk SVH manipulating
  a tweezer-like tool (70.8% success rate).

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

### Aero Hand Open (TetherIA)
- No individual-paper or survey use in a learning-method study found. The hand is
  marketed toward RL/embodied-AI research (docs site has a "Sim and RL" page), but no
  specific paper reporting results was located.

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
