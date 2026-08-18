"""
E0 -- drive the LEAP Hand and print what you are actually commanding.

The point of this script is literacy, not a result. It answers, concretely:
what is in `data.ctrl`, what units, in what order, and what does the shipped
menagerie model give you for free (answer: less than you would assume -- there is
no object, no wrist, and no manipulation scene anywhere in leap_hand/).

Prints the joint <-> actuator <-> ctrlrange map, reports the fingertip positions
at the neutral pose (used to place the cube in models/leap_task_scene.xml), and
optionally renders an open -> close -> spread sweep to a GIF.

Run with:
    uv run experiments/leap/e0_drive.py
    uv run experiments/leap/e0_drive.py --gif
    uv run experiments/leap/e0_drive.py --scene task
"""

import argparse

import mujoco
import numpy as np

from _common import (
    ASSETS_DIR,
    LEAP_DIR,
    MODELS_DIR,
    TIP_BODIES,
    Renderer,
    actuator_names,
)

SWEEP_SECONDS = 6.0


def print_actuator_map(model):
    """The map you need before you can command anything: which index of
    data.ctrl is which physical joint, and what range it accepts."""
    print(f"\n=== actuator map  (nu={model.nu}, nq={model.nq}, nv={model.nv})")
    print(f"{'i':>3s}  {'actuator':<14s} {'joint':<10s} {'ctrlrange (rad)':<20s} "
          f"{'kp':>6s} {'kv':>6s}  {'forcerange':<14s}")
    for i in range(model.nu):
        act = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i)
        jnt_id = model.actuator_trnid[i, 0]
        jnt = mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, jnt_id)
        lo, hi = model.actuator_ctrlrange[i]
        # For a <position> actuator MuJoCo stores kp in gainprm[0] and -kp, -kv
        # in biasprm[1:3]; kv is the damping term added by the built-in servo.
        kp = model.actuator_gainprm[i, 0]
        kv = -model.actuator_biasprm[i, 2]
        if model.actuator_forcelimited[i]:
            flo, fhi = model.actuator_forcerange[i]
            frange = f"{flo:.3f}..{fhi:.3f}"
        else:
            frange = "UNLIMITED"
        print(f"{i:3d}  {act:<14s} {jnt:<10s} [{lo:+.3f}, {hi:+.3f}]{'':6s} "
              f"{kp:6.2f} {kv:6.3f}  {frange:<14s}")

    n_unlimited = int(np.sum(~model.actuator_forcelimited[: model.nu].astype(bool)))
    print(f"\n  {n_unlimited}/{model.nu} actuators have no torque limit at all.")


def print_scene_contents(model):
    """What the shipped model does and does not contain. The absences are the
    finding -- every LEAP paper supplies these three things privately."""
    print("\n=== scene contents")
    n_free = int(np.sum(model.jnt_type[: model.njnt] == mujoco.mjtJoint.mjJNT_FREE))
    print(f"  bodies                {model.nbody}")
    print(f"  free joints           {n_free}   (movable objects; 0 = nothing to manipulate)")
    print(f"  touch sensors         "
          f"{int(np.sum(model.sensor_type[: model.nsensor] == mujoco.mjtSensor.mjSENS_TOUCH))}")
    print(f"  sites                 {model.nsite}   (a touch sensor needs one to attach to)")
    print(f"  sensors (all types)   {model.nsensor}")
    print(f"  timestep              {model.opt.timestep}  ({1/model.opt.timestep:.0f} Hz)")
    print(f"  gravity               {model.opt.gravity}")


def print_tip_positions(model, data):
    """Fingertip world positions at the neutral pose -- this is how the cube
    placement in leap_task_scene.xml was chosen."""
    mujoco.mj_forward(model, data)
    print("\n=== fingertip positions at qpos=0 (world frame, meters)")
    tips = []
    for name in TIP_BODIES:
        bid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, name)
        if bid < 0:
            continue
        pos = data.xpos[bid]
        tips.append(pos)
        print(f"  {name:<8s} {np.array2string(pos, precision=4, suppress_small=True)}")
    if tips:
        centroid = np.mean(tips, axis=0)
        print(f"  {'centroid':<8s} {np.array2string(centroid, precision=4, suppress_small=True)}")

    palm = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "palm")
    if palm >= 0:
        print(f"  {'palm':<8s} {np.array2string(data.xpos[palm], precision=4, suppress_small=True)}")


def sweep(model, data, renderer=None):
    """Open -> close -> spread, so you can see each actuator group move."""
    names = actuator_names(model)
    idx = {n: i for i, n in enumerate(names)}
    lo, hi = model.actuator_ctrlrange[:, 0], model.actuator_ctrlrange[:, 1]
    n_steps = int(SWEEP_SECONDS / model.opt.timestep)

    flex = [idx[n] for n in names if n.endswith(("_mcp_act", "_pip_act", "_dip_act", "_ipl_act"))]
    spread = [idx[n] for n in names if n.endswith("_rot_act")]

    for step in range(n_steps):
        t = step * model.opt.timestep
        ctrl = np.zeros(model.nu)
        if t < 4.0:
            # two full flex/extend cycles
            phase = 0.5 * (1 - np.cos(2 * np.pi * t / 2.0))
            ctrl[flex] = phase * 0.9
        else:
            # then abduct/adduct
            phase = np.sin(2 * np.pi * (t - 4.0) / 2.0)
            ctrl[spread] = phase * 0.8
        data.ctrl[:] = np.clip(ctrl, lo, hi)
        mujoco.mj_step(model, data)
        if renderer is not None:
            renderer.maybe_capture(data)

    print(f"\n=== swept {n_steps} steps ({SWEEP_SECONDS}s) without error")
    print(f"  final |qpos| max deviation: {np.abs(data.qpos[: model.nu]).max():.4f} rad")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scene",
        choices=("menagerie", "task"),
        default="menagerie",
        help="menagerie = the shipped scene_right.xml; task = our hand+cube scene",
    )
    parser.add_argument("--gif", action="store_true", help="render the sweep to a gif")
    args = parser.parse_args()

    if args.scene == "menagerie":
        xml = LEAP_DIR / "scene_right.xml"
    else:
        xml = MODELS_DIR / "leap_task_scene.xml"

    print(f"loading {xml}")
    model = mujoco.MjModel.from_xml_path(str(xml))
    data = mujoco.MjData(model)

    print_actuator_map(model)
    print_scene_contents(model)
    print_tip_positions(model, data)

    renderer = Renderer(model) if args.gif else None
    mujoco.mj_resetData(model, data)
    sweep(model, data, renderer)

    if renderer is not None:
        renderer.save(ASSETS_DIR / f"e0_sweep_{args.scene}.gif")


if __name__ == "__main__":
    main()
