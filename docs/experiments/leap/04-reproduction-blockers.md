# E4 — reproduction blocker log: LEAP Hand blind in-hand cube rotation

**Target:** `shaw-2023-leap` §VI-D — blind in-hand cube rotation, GRU policy
trained with PPO + BPTT in Isaac Gym, transferred zero-shot to the real hand.

**Attempted:** reconstruct the training setup from released artifacts only. No
training was run (sim-only, no GPU committed). The question is not "does it
retrain" but **"is everything needed to retrain it obtainable, and how long does
finding out take?"** — because this is the protocol we are about to apply to
180-220 papers in Weeks 3-4.

**Time spent: under one hour.** That is the number that matters for scheduling.

## What is released

| artifact | status | where |
|---|---|---|
| Hand URDF / CAD / BOM | **yes** | `leaphand.com`, `dex-urdf` |
| Sim environment | **yes** | `LEAP_Hand_Sim`, task `LeapHandRot` |
| Reward function coefficients | **yes** | `cfg/task/LeapHandRot.yaml` |
| Domain randomization ranges | **yes** | same file, `randomization:` block |
| Control frequency | **yes** | `controlFrequencyInv: 6` @ `dt: 0.0083333` → 20 Hz |
| Trained policy checkpoint | **yes** | `runs/pretrained/nn/LeapHand.pth` |
| License | **yes** | MIT |
| MJCF | **yes**, third-party | `mujoco_menagerie/leap_hand` (derived from the URDF, not authored by the LEAP team) |

The published DR block, verbatim:

```yaml
randomizeMass: True          # 0.01 – 0.25
randomizeCOM: True           # -0.01 – 0.01
randomizeFriction: True      # 0.3 – 3.0
randomizeScale: True         # [0.95, 0.9, 1.0, 1.05, 1.1]
randomizePDGains: True       # P 2.9–3.1, D 0.09–0.11
```

Reward terms: rotation reward 0.0, object linear velocity −0.3, pose difference
−0.1, torque −0.1, work −1.0, finite-difference rotation bonus 1.25, object
fallen −10.

**This is an unusually complete release.** On the `coding-schema.md` §F fields,
LEAP scores `yes` on `code_released`, `cad_bom_released`, `sim_model_released`,
and `hardware_reproducible_under_5k`. It sits near the top of the distribution,
not the middle. Any conclusion drawn from this one paper is a *best case*.

## What blocks reproduction anyway

**1. Isaac Gym Preview 4 is discontinued.** NVIDIA's own page: *"Note: This is
legacy software. Developers may download and continue to use it, but it is no
longer supported."* Users are directed to Isaac Lab, which is not API-compatible.
The download persists in an archive today; nothing guarantees it will. Reproducing
this result in 2026 means standing up a dead framework, and reproducing it in 2030
may mean it cannot be done at all.

This is a **platform-level** blocker, not a LEAP-specific one. Every Isaac
Gym–trained result in the corpus inherits it, which is a large fraction of the
RL-sim2real literature from 2021-2024. It is a survey-scale finding, not a
one-paper footnote.

**2. Not stated anywhere we could find:** training wall-clock time, GPU model or
count, random seeds, number of runs behind the reported success rates, and
observation/action noise (the config's `randomization:` block has none). So the
checkpoint can be *evaluated* but the training result cannot be *replicated* —
those are different claims, and the coding schema should not collapse them.

**3. No published scripted-grasp or static-scene baseline.** There is no released
non-learned LEAP manipulation scene at all, which is why E0-E3 had to build
`models/_task_world.xml` from scratch rather than adopt one.

**4. Independent replication: none found.** `replicated_by_others` = `unclear`
after one pass. Not searched exhaustively; do not record as `no`.

## Consequences for the audit protocol

1. **`code_released: yes` is too coarse.** LEAP releases code *and* a checkpoint
   *and* hyperparameters, and still cannot be retrained by a stranger today.
   Recommend splitting §F into `artifacts_released` and `dependency_obtainable`,
   the latter coded against whether the required framework version is still
   distributed and supported.
2. **Add a `sensor_model_released` field**, per [E3](03-touch-sensitivity.md).
3. **Distinguish "evaluable" from "replicable."** A released checkpoint gets you
   the first, not the second.
4. **Deprecated-dependency count is a headline number.** "N of 200 papers depend
   on a discontinued simulator" is the kind of quantitative claim the survey is
   built to make, and no competing survey reports it. Worth adding a column now,
   before Tier-1 coding starts.
5. **The protocol scales.** Under an hour for the best-documented paper in the
   corpus; budget 2-4x for typical ones. The 8-week schedule survives — do not cut
   the schema on these grounds.

## Caveats

- Assessed from repository and documentation contents, not by executing the code.
  Nothing here claims the released artifacts *fail*, only what is and is not
  obtainable.
- Single-pass search for independent replications; recorded as `unclear`.
