# Glossary

Definitions for the vocabulary used across `docs/hardware/` and `docs/survey/`. Written
for a reader who knows robotics broadly but has not worked on hands specifically.

Each entry says what the term means **and why this survey cares** — most of these terms
are the name of a column in `hands.csv`, and several of them are columns where sources
disagree with each other. Where a term is a controlled vocabulary value, the permitted
values are listed; do not coin new ones (see `README.md` and `../survey/coding-schema.md`).

---

### Accuracy (vs repeatability)

**Accuracy** is how close the hand gets to the *commanded* position; **repeatability**
is how close it gets to the *same* position across repeated attempts. A hand can be
highly repeatable and badly inaccurate — it lands in the same wrong place every time,
which calibration can fix. Accuracy is almost never published for hands, and
repeatability barely more often; `repeatability_mm` is one of the emptiest columns in
`hands.csv`, which is itself a finding.

### Adaptive grasping (self-adaptive, form-closure by compliance)

A grasp where the mechanism conforms to object shape without the controller knowing that
shape, usually through [underactuation](#underactuation) plus springs or differential
linkages. Underactuated hands (BarrettHand, Inspire RH56, Schunk SVH) get much of their
grasp quality from mechanics rather than policy. This matters for the survey's core axis:
a paper that reports a high grasp success rate on an adaptive hand is partly reporting a
property of the hardware, not of the learning method.

### Anthropomorphic / isomorphic

**Anthropomorphic** means human-*like* in shape or proportion. **Isomorphic** is the
stronger claim of matching human hand kinematics joint-for-joint. Vendors use both terms
loosely and as marketing. Neither term implies anything about actuation, DoF, or
backdrivability, and the research stubs are explicitly instructed not to infer those from
this language.

### Backdrivable / backdrivability

Whether an external force applied to the fingertip can drive the joint backwards through
the transmission — i.e. whether you can push the finger and have the motor turn. High
gear ratios and worm drives are non-backdrivable; direct-drive and low-ratio tendon
systems tend to be backdrivable.

Why it matters: backdrivability is the single best proxy for whether a hand can survive
contact-rich manipulation and whether torque/impedance control is viable at all. A
non-backdrivable hand under a contact-heavy RL policy breaks fingers or objects. It is
also **80% `unclear`** across `hands.csv` and is pre-flagged in
`../survey/coding-schema.md` as an expected inter-rater disagreement — vendors rarely
state it, and coders infer it differently.

### BLDC-direct

Brushless DC motors driving joints directly (or through a low reduction) rather than via
tendons. One of the `actuation` vocabulary values. Tends to imply backdrivability and
good torque control, at the cost of size — which is why BLDC-direct hands are usually
bulkier than tendon hands of the same DoF.

### Comms

The physical/logical interface between host and hand: `EtherCAT`, `CAN`, `RS-485`, `USB`,
`Ethernet`. Bandwidth and latency here set a hard ceiling on `control_freq_hz`, and the
protocol determines how much integration work a lab faces. EtherCAT hands (Shadow) reach
1 kHz; RS-485 servo-bus hands generally do not.

### Compliance

The inverse of stiffness — how much the hand deflects under load. Can be **passive**
(springs, elastic tendons, soft materials) or **active** (impedance control in software).
Passive compliance is a hardware property that survives control-loop failures; active
compliance is not. Distinguishing the two is often impossible from vendor literature,
which is why the survey records the hardware claim rather than the behavioural claim.

### Control frequency (`control_freq_hz`)

The maximum rate at which the host can command the hand. Contact-rich policies are
sensitive to this: force control generally wants ≥500 Hz, while a position-controlled
pick-and-place policy is comfortable at 30-60 Hz. When a paper does not report its
control frequency, its contact behaviour cannot be reproduced — hence its presence in
both the hardware table and the paper coding schema.

### Coupled joints

Two or more joints driven by one actuator through a mechanical linkage, so they cannot
move independently. The DIP and PIP joints of a human-like finger are the standard case.

This is the source of the single biggest measurement problem in the whole hardware
literature. The Shadow Dexterous Hand has **24 joints driven by 20 motors**; the vendor
and both OpenAI papers call it 24 DoF, while a competing survey calls it 20 DoF because
it counts independent freedoms after coupling. Both are defensible, neither is wrong, and
almost no source states which convention it is using. See the headline finding in
`hardware-comparison.md` — and the resulting rule below.

### DoF (degrees of freedom) vs DoA (degrees of actuation)

**DoF** = independent ways the mechanism can move. **DoA** = the number of independent
actuators. `n_dof == n_doa` means fully actuated; `n_dof > n_doa` means
[underactuated](#underactuation).

**This survey's tie-break rule:** `n_dof` counts **kinematic joints before coupling**;
`n_doa` counts **independent actuators**. Any source reporting post-coupling DoF is
recoded to the joint count and the discrepancy is logged in `## Conflicts noted`. Without
this rule, three coders produce three different Shadow rows and the underactuation signal
the whole schema rests on turns into noise.

### Domain randomization

Randomizing simulator parameters — masses, friction, latency, textures, actuator gains —
during training so the resulting policy is robust to the ones that are wrong. The standard
tool for closing the [sim2real gap](#sim2real-gap). Its presence in a paper is a signal
that the authors did not trust their hand model, which is exactly what the MuJoCo
fidelity audit in `../survey/` is measuring independently.

### Fingertip force (`fingertip_force_n`)

Force in newtons deliverable at the fingertip, as published. Beware: vendors variously
quote peak vs continuous force, pinch force vs single-finger push force, and sometimes
grip force at the palm. The RUKA row in `hands.csv` carries two figures (4.2 N max, 2.74 N
pinch) that are probably different quantities rather than a disagreement — a good example
of why the raw phrasing is preserved rather than normalized.

### Force-torque-only sensing

One of the `tactile_type` values. The hand has force or torque measurement (often at the
fingertip or joint) but no spatially distributed contact sensing — it can tell you *how
hard*, not *where*. Distinguishing this from real tactile arrays matters because papers
frequently describe force-torque-only hardware as "tactile," which inflates apparent
tactile adoption across the field.

### Hand class (`hand_class`)

Controlled vocabulary: `parallel` (two-jaw gripper), `underactuated`,
`fully-actuated-rigid`, `tendon-driven`, `soft`, `hybrid`. Note that these categories
overlap in reality — a tendon-driven hand is usually also underactuated — so the value
records the *primary* design identity, and the actual joint/actuator counts in `n_dof`
and `n_doa` carry the real information.

### Imitation-teleop / imitation-human-video

Two `method_family` values that are often conflated. **`imitation-teleop`** learns from
demonstrations collected by a human driving the robot (via a glove, VR, or a retargeting
rig), so the demonstrations are already in the robot's action space.
**`imitation-human-video`** learns from video of a human hand, which requires solving
retargeting from human to robot morphology. The second is much harder and is far more
sensitive to how anthropomorphic the hand is — a direct hardware-algorithm dependency,
which is why the two are kept separate.

### Joint torque sensing (`joint_torque_sensing`)

Whether the hand measures torque at each joint, typically via strain gauges or motor
current. Required for genuine impedance and force control; motor-current estimation is a
weaker substitute that some vendors count and some do not. Another column where the
answer is frequently `unclear`.

### MJCF

The MuJoCo XML model format (`.xml`, MuJoCo Modeling Format). `sim_model_mjcf` records
whether a public MJCF exists for the physical hand. An MJCF's existence says nothing about
its *fidelity* — the model may have invented inertias, wrong joint limits, or no tendon
coupling at all. That gap between "a model exists" and "the model matches the datasheet"
is the point of the sim-fidelity audit.

### MuJoCo Menagerie

Google DeepMind's curated repository of MuJoCo models (`mujoco_menagerie/` in this repo).
The `menagerie_dir` column records which directory, if any, corresponds to a hand — and
is filled **from the local clone, never from the web**, because it is the one column where
we have ground truth on disk. Most hands in `hands.csv` have `none`.

### Payload (`payload_kg`)

Rated mass the hand can grasp and hold. Rarely defined consistently: some vendors mean a
power grasp on a friction-friendly object, some mean a pinch, and some appear to mean
the arm's payload. Treat cross-hand payload comparisons with suspicion.

### Proprioception

The hand's sense of its own configuration — joint angles, motor currents, tendon
tensions — as opposed to sensing the outside world. `proprioception_only` in the coding
schema flags policies that use no tactile or visual feedback at all. A surprising fraction
of celebrated in-hand manipulation results are proprioception-only, which is a claim about
what the *task* needed, not evidence that touch is unnecessary.

### Repeatability (`repeatability_mm`)

See [accuracy](#accuracy-vs-repeatability). 80% `unclear` in `hands.csv`.

### RL-sim2real / RL-real

`RL-sim2real` trains in simulation and transfers to hardware, usually with
[domain randomization](#domain-randomization); `RL-real` trains on the physical robot.
The distinction is a hardware-requirement signal: `RL-real` demands a hand that survives
thousands of contact-rich exploration episodes, which is a far stronger durability and
[backdrivability](#backdrivable--backdrivability) claim than `RL-sim2real` makes.

### SEA (series elastic actuator)

An actuator with a deliberate compliant element (usually a spring) in series between motor
and load. Deflection of that spring measures force directly and protects the transmission
from impact. One of the `actuation` vocabulary values. Buys robustness and force sensing
at the cost of bandwidth.

### Shear vs normal force

**Normal** force is perpendicular to the contact surface (how hard you press); **shear**
is tangential (how hard you drag). Slip detection depends on shear, and most cheap tactile
sensors measure only normal force. A hand advertised as "tactile" that cannot sense shear
cannot detect incipient slip — a concrete capability difference the survey's sensing
section should surface rather than flatten into a yes/no `tactile_present`.

### Sim2real gap

The performance drop when a policy trained in simulation runs on real hardware. Sources
include unmodelled contact dynamics, wrong inertial parameters, actuator latency, and
sensor noise. For hands the dominant contributors are contact modelling and tendon
coupling — both of which are exactly what MJCF models most often simplify away.

### Taxel

A tactile pixel: one addressable sensing element in a tactile array, by analogy with
"pixel." `tactile_taxels` counts total channels across the hand; for
[vision-based](#tactile-modalities) sensors it records image resolution instead, since
those have no discrete elements. Taxel counts are not comparable across modalities —
1,000 "taxels" of camera resolution and 1,000 discrete capacitive pads are very different
instruments — so the count should always be read together with `tactile_type`.

### Tactile coverage (`tactile_coverage`)

Controlled vocabulary: `fingertip`, `fingertip+phalanx`, `full-hand`, `none`. Coverage is
often more decisive than resolution: in-hand reorientation needs contact information from
the phalanges and palm, not just the fingertips, because that is where the object rests
during regrasping. Almost every tactile-equipped hand in `hands.csv` is fingertip-only.

### Tactile modalities

The `tactile_type` vocabulary, with what each actually is:

- **`vision-based`** — a camera images a deformable gel or membrane from inside
  (GelSight/DIGIT lineage). Very high spatial resolution and good geometry recovery;
  bulky, and adds camera latency.
- **`resistive`** — force-sensitive resistors (FSRs) change resistance under load. Cheap
  and simple; drifty, hysteretic, normal-force only.
- **`capacitive`** — measures capacitance change as a dielectric layer compresses. Good
  sensitivity and array density; susceptible to electrical interference.
- **`barometric`** — sealed MEMS pressure sensors under an elastomer. Robust and cheap
  with a genuine force reading; low spatial resolution.
- **`magnetic`** — a magnet in an elastomer over Hall-effect sensors; deflection is read
  as field change. Can recover [shear](#shear-vs-normal-force) as well as normal force.
- **`force-torque-only`** — see [above](#force-torque-only-sensing). Not spatially
  distributed; included in the vocabulary precisely so it is not silently counted as
  tactile.
- **`none`**.

### Tactile present (`tactile_present`): yes / no / `optional`

`optional` means available as an add-on SKU rather than standard. The distinction matters
for cost-capability analysis: a hand whose tactile sensing is a paid option is, for most
labs' purposes, a hand without tactile sensing. Several rows in `hands.csv` are `optional`
where surveys record them as tactile-equipped.

### Tendon-driven / tendon-remote

Joints driven by cables routed over pulleys rather than by a motor at the joint. The
motors usually sit in the forearm or an external pack (**remote actuation**), which keeps
the fingers slim and low-inertia — the main reason human-scale high-DoF hands are almost
all tendon-driven. Costs: friction and hysteresis in the routing, cable stretch and
creep, tendon breakage as a recurring maintenance burden, and harder-to-model dynamics
(a known contributor to the [sim2real gap](#sim2real-gap)).

Note also that `mass_g` for remote-actuated hands is ambiguous — hand only, or hand plus
actuator pack? `README.md` specifies hand-only unless stated, but sources frequently do
not say.

### Underactuation

Fewer actuators than joints (`n_dof > n_doa`), with the remaining freedoms determined by
mechanics — springs, differentials, or [coupled joints](#coupled-joints). Buys
[adaptive grasping](#adaptive-grasping-self-adaptive-form-closure-by-compliance), low
cost, and low mass; gives up independent joint control, which is what in-hand
reorientation needs. The `n_dof` vs `n_doa` difference is the survey's underactuation
signal and the reason both columns exist separately.

### URDF

Unified Robot Description Format, the ROS-lineage XML robot model. More widely published
than [MJCF](#mjcf) and convertible to it, but URDF cannot natively express tendon coupling
or closed kinematic loops — so converting an underactuated tendon hand from URDF to MuJoCo
silently produces a fully-actuated model unless someone fixes it by hand. This is a
concrete, checkable mechanism for sim-fidelity loss.

### VLA / foundation

`method_family` value for vision-language-action and large pretrained manipulation models.
The original 15-hand pass found **no** source-attributed VLA cell at all. The 25-hand
expansion added two — Figure's Helix and 1X's Redwood — and **both are vendor claims with
no paper, benchmark, or success rate behind them**, marked `†` in `learning-methods.md`.
So the column is no longer empty, but VLA methods on dexterous hands remain unevidenced in
the peer-reviewed literature this dataset covers. An empty or vendor-only column with a
clear definition is evidence about the field; an absent column is not.

---

## Provenance vocabulary

The four `Type:` tags in `sources.md`, in descending order of trust:

| Tag | What it is | How to weigh it |
|---|---|---|
| `individual-paper` | A specific paper, read directly | Strongest. Numbers were subject to review and the setup is usually described. |
| `datasheet` | Manufacturer spec sheet or manual | Strong for mechanical specs; vendors have a commercial interest but manuals are usually literal. |
| `survey` | Another survey's summary of someone else's work | Weaker — propagates upstream errors, and may silently renormalize conventions (see [coupled joints](#coupled-joints)). Cite alongside the primary source, never instead of it. |
| `product-page` | Vendor web page, press release, or tech press | Weakest. Prices are volatile, so `price_year` is mandatory. Marketing language must not be read as a spec claim. |

Where a fact is supported by **both** an individual paper and a survey, cite both: the
agreement is itself evidence, and the disagreements are what the survey exists to surface.

### Why `unclear` is a finding

`unclear` means "no source we found states this," not "we did not look." It is recorded as
a value, not left blank — a blank cell is a bug, because you cannot tell it apart from an
oversight.

The point is that the distribution of `unclear` is a result. "12 of 15 hands do not publish
a repeatability figure" and "12 of 15 do not state whether the hand is backdrivable" are
publishable sentences about the state of the field, and both properties are first-order
inputs to contact-rich policy design. A fully populated table would not be a better
table — it would be evidence that someone filled cells from memory.
