"""
Shared plumbing for the LEAP Hand experiments.

Everything in experiments/leap/ drives the *same* scripted grasp on the *same*
scene, so that the only thing varying between experiments is the one modeling
choice under test (torque ceiling, control rate, tactile sensor geometry). If the
grasp itself changed between runs the numbers would not be comparable, and the
whole point is to produce comparable numbers.

Nothing here trains anything. `data.ctrl` on the LEAP MJCF is a *position target*
in radians, one per joint, and `kp=3.0 kv=0.01` is the entire controller.
"""

import csv
from pathlib import Path

import mujoco
import numpy as np

REPO = Path(__file__).resolve().parent.parent.parent
MENAGERIE = REPO / "mujoco_menagerie"
LEAP_DIR = MENAGERIE / "leap_hand"
MODELS_DIR = Path(__file__).resolve().parent / "models"
DOCS_DIR = REPO / "docs" / "experiments" / "leap"
ASSETS_DIR = REPO / "assets" / "experiments" / "leap"

# The 16 actuators, in MJCF declaration order (right_hand.xml lines 111-132).
# if/mf/rf = index/middle/ring finger, th = thumb.
#   mcp = flexion at the knuckle, rot = the abduction/adduction axis that is
#   LEAP's actual contribution, pip/dip = the two joints further out.
FINGERS = ("if", "mf", "rf")
FINGER_JOINTS = ("mcp", "rot", "pip", "dip")
THUMB_JOINTS = ("cmc", "axl", "mcp", "ipl")

# Fingertip bodies -- where a real LEAP would have tactile sensing and does not.
TIP_BODIES = ("if_ds", "mf_ds", "rf_ds", "th_ds")

# The scripted grasp, as a list of (label, seconds, {actuator_name: target_rad}).
# Any actuator not named in a phase holds its previous target. These numbers were
# tuned by hand against the cube in leap_task_scene.xml -- they are not from the
# LEAP paper, which does not publish a scripted grasp (see 04-reproduction-blockers).
GRASP_PHASES = (
    ("settle", 0.5, {}),  # let the cube come to rest in the palm
    (
        "preshape",
        0.5,
        {
            "if_rot_act": 0.0,
            "mf_rot_act": 0.0,
            "rf_rot_act": 0.0,
            "th_cmc_act": 0.9,
            "th_axl_act": 0.6,
        },
    ),
    (
        "close",
        1.0,
        {
            "if_mcp_act": 0.85,
            "if_pip_act": 0.75,
            "if_dip_act": 0.55,
            "mf_mcp_act": 0.85,
            "mf_pip_act": 0.75,
            "mf_dip_act": 0.55,
            "rf_mcp_act": 0.85,
            "rf_pip_act": 0.75,
            "rf_dip_act": 0.55,
            "th_mcp_act": 0.9,
            "th_ipl_act": 0.7,
        },
    ),
    ("squeeze", 1.5, {}),  # hold the closed target; this is where torque peaks
)

GRASP_DURATION = sum(seconds for _, seconds, _ in GRASP_PHASES)


def actuator_names(model):
    return [
        mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i) for i in range(model.nu)
    ]


def joint_names(model):
    return [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i) for i in range(model.njnt)]


def build_ctrl_schedule(model, timestep=None, phase_seconds=None):
    """Expand GRASP_PHASES into a (n_steps, nu) array of position targets.

    Targets are ramped linearly within each phase rather than stepped, because a
    step command on a kp=3 position servo produces a torque spike that is an
    artifact of the command shape, not of the grasp -- and E1 is measuring torque.

    `phase_seconds` overrides individual phase durations, e.g. {"close": 0.1} for
    a fast snap-close. E2 uses this: how fast the hand is commanded to move is what
    determines whether control rate matters at all.
    """
    timestep = timestep if timestep is not None else model.opt.timestep
    phase_seconds = phase_seconds or {}
    names = actuator_names(model)
    index = {name: i for i, name in enumerate(names)}

    # Start from each joint's neutral (0 rad) target, clipped into ctrlrange.
    current = np.zeros(model.nu)
    lo, hi = model.actuator_ctrlrange[:, 0], model.actuator_ctrlrange[:, 1]
    current = np.clip(current, lo, hi)

    chunks = []
    for label, seconds, targets in GRASP_PHASES:
        seconds = phase_seconds.get(label, seconds)
        n_steps = max(1, int(round(seconds / timestep)))
        goal = current.copy()
        for name, value in targets.items():
            if name not in index:
                raise KeyError(f"unknown actuator {name!r}; model has {names}")
            goal[index[name]] = value
        goal = np.clip(goal, lo, hi)

        # linear ramp from current -> goal over the phase
        alphas = np.linspace(0.0, 1.0, n_steps, endpoint=True)[:, None]
        chunks.append(current[None, :] * (1 - alphas) + goal[None, :] * alphas)
        current = goal

    return np.concatenate(chunks, axis=0)


def phase_bounds(model, timestep=None):
    """(label, start_step, end_step) for each grasp phase, for slicing logs."""
    timestep = timestep if timestep is not None else model.opt.timestep
    bounds = []
    step = 0
    for label, seconds, _ in GRASP_PHASES:
        n_steps = max(1, int(round(seconds / timestep)))
        bounds.append((label, step, step + n_steps))
        step += n_steps
    return bounds


def cube_body_id(model):
    return mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "cube")


def cube_pos(model, data):
    return data.xpos[cube_body_id(model)].copy()


def write_csv(path, rows):
    if not rows:
        print(f"no rows to write to {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {path}")


class Renderer:
    """Offscreen render to a GIF. Same flip/frame-skip approach as
    sample/panda_pick_cube.py, but against raw MuJoCo rather than robosuite."""

    def __init__(self, model, width=480, height=360, frame_skip=10, camera=-1):
        self.model = model
        self.frame_skip = frame_skip
        self.camera = camera
        self._renderer = mujoco.Renderer(model, height=height, width=width)
        self.frames = []
        self._step = 0

    def maybe_capture(self, data):
        if self._step % self.frame_skip == 0:
            self._renderer.update_scene(data, camera=self.camera)
            self.frames.append(self._renderer.render())
        self._step += 1

    def save(self, path, fps=25):
        import imageio

        path.parent.mkdir(parents=True, exist_ok=True)
        imageio.mimsave(path, self.frames, fps=fps, palettesize=64, subrectangles=True)
        print(f"saved gif with {len(self.frames)} frames to {path}")
