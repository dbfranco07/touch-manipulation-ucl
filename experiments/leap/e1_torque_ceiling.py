"""
E1 -- how much of the LEAP model's grip strength is physically available?

The menagerie LEAP model has 16 <position> actuators with kp=3.0 and *no*
forcerange (see e0_drive.py output: 16/16 UNLIMITED). A position servo with no
torque limit will produce whatever torque the tracking error demands, so the
harder you command it to squeeze, the stronger the hand gets -- without bound.
Real Dynamixel XC330-M288-T servos stall at 0.93 N.m.

This script sweeps the commanded squeeze depth (how far *past* contact the
position target is set -- exactly the thing a saturating RL policy does), and for
each depth measures:

  * peak per-joint actuator torque, against the datasheet stall torque
  * pull-out force: the force in newtons needed to drag the cube out of the grasp

and does it twice, once with the model as shipped and once with actuator torque
clamped to the datasheet value. The comparison the survey wants is the second
curve diverging from the first, and where.

The LEAP paper's Table III reports a measured pull-out force of 19.5 N for the
real hand, which gives us a rare direct sim-vs-hardware anchor on the one force
number the paper actually publishes.

Datasheet source `robotis-2026-xc330-datasheet` (docs/hardware/sources.md #38):
stall torque 0.69 N.m @ 3.7 V, 0.93 N.m @ 5.0 V (recommended), 1.10 N.m @ 6.0 V.
Note this is *stall*, an absolute ceiling reachable only momentarily -- continuous
torque is a fraction of it. Comparing against stall is therefore generous to the
simulator, which makes any exceedance a conservative finding.

Run with:
    uv run experiments/leap/e1_torque_ceiling.py
    uv run experiments/leap/e1_torque_ceiling.py --csv
"""

import argparse

import mujoco
import numpy as np

from _common import (
    DOCS_DIR,
    MODELS_DIR,
    actuator_names,
    build_ctrl_schedule,
    cube_body_id,
    write_csv,
)

# ROBOTIS XC330-M288-T stall torque at the recommended 5.0 V operating voltage.
STALL_TORQUE_NM = 0.93
STALL_TORQUE_BY_VOLTAGE = {3.7: 0.69, 5.0: 0.93, 6.0: 1.10}

# Real-hand anchor: LEAP paper (shaw-2023-leap) Table III pull-out force.
PAPER_PULLOUT_N = 19.5

# Extra radians added to every flexion target during the squeeze phase. 0.0 is the
# nominal grasp from _common.GRASP_PHASES; higher values command the fingers to
# close further *through* the cube, which they cannot do, so the error -- and hence
# the torque -- keeps growing.
SQUEEZE_DEPTHS = (0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0)

# Actuators that close the hand. The rot (abduction) joints are excluded because
# squeezing harder is a flexion command, not a spread command.
FLEXION_SUFFIXES = ("_mcp_act", "_pip_act", "_dip_act", "_ipl_act", "_cmc_act")

# Pull-out test: ramp an upward force on the cube until it leaves the grasp.
PULLOUT_MAX_N = 60.0
PULLOUT_SECONDS = 3.0
PULLOUT_ESCAPE_M = 0.03  # cube counts as pulled out once it moves this far


def load():
    model = mujoco.MjModel.from_xml_path(str(MODELS_DIR / "leap_task_scene.xml"))
    return model, mujoco.MjData(model)


def apply_clamp(model, limit_nm):
    """Give every actuator the real servo's torque limit. Done on the compiled
    model rather than by editing XML, so the shipped menagerie file is untouched
    and the two conditions are otherwise bit-identical."""
    model.actuator_forcelimited[:] = 1
    model.actuator_forcerange[:, 0] = -limit_nm
    model.actuator_forcerange[:, 1] = limit_nm


def run_grasp(model, data, squeeze_depth):
    """Run the scripted grasp with an extra `squeeze_depth` rad on the flexion
    targets. Returns peak |torque| per actuator over the squeeze phase."""
    names = actuator_names(model)
    flex = np.array([n.endswith(FLEXION_SUFFIXES) for n in names])
    lo, hi = model.actuator_ctrlrange[:, 0], model.actuator_ctrlrange[:, 1]

    schedule = build_ctrl_schedule(model)
    # Only deepen the final (squeeze) phase's target, ramped in over the close
    # phase so we are not measuring a step-command transient.
    deepened = schedule.copy()
    n = len(schedule)
    ramp = np.clip(np.linspace(-1.0, 2.0, n), 0.0, 1.0)[:, None]
    deepened = np.clip(deepened + ramp * squeeze_depth * flex[None, :], lo, hi)

    mujoco.mj_resetData(model, data)
    peak = np.zeros(model.nu)
    # Ignore the settle phase; torque there is just the hand holding its own pose.
    settle_steps = int(0.5 / model.opt.timestep)
    for i, ctrl in enumerate(deepened):
        data.ctrl[:] = ctrl
        mujoco.mj_step(model, data)
        if i >= settle_steps:
            peak = np.maximum(peak, np.abs(data.actuator_force))
    return peak, deepened[-1]


def settle_and_check(model, data, hold_ctrl, seconds=0.4):
    """Hold the closed grasp with no external force and report whether the cube is
    still held.

    This guard exists because of a real failure mode found while building E1: at
    large squeeze depths the unlimited-torque model does not merely grip harder,
    it *ejects* the cube. Without this check the pull-out test then measures the
    force needed to move an already-airborne cube, which is not a grip strength
    and would silently pollute the table.
    """
    cid = cube_body_id(model)
    cube_geom = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube")
    for _ in range(int(seconds / model.opt.timestep)):
        data.ctrl[:] = hold_ctrl
        mujoco.mj_step(model, data)

    n_contacts = sum(
        1
        for c in data.contact[: data.ncon]
        if cube_geom in (c.geom1, c.geom2)
    )
    speed = float(np.linalg.norm(data.cvel[cid, 3:]))
    retained = n_contacts >= 2 and speed < 0.05
    return retained, n_contacts, speed


def pullout_force(model, data, hold_ctrl):
    """With the grasp held, ramp an upward force on the cube and report the force
    at which it escapes. This is the simulated analogue of the LEAP paper's
    grip-strength test."""
    cid = cube_body_id(model)
    start = data.xpos[cid].copy()
    n_steps = int(PULLOUT_SECONDS / model.opt.timestep)

    for i in range(n_steps):
        force = PULLOUT_MAX_N * (i / n_steps)
        data.ctrl[:] = hold_ctrl
        data.xfrc_applied[cid] = 0.0
        data.xfrc_applied[cid, 2] = force  # +z pulls the cube out of the cupped palm
        mujoco.mj_step(model, data)
        if np.linalg.norm(data.xpos[cid] - start) > PULLOUT_ESCAPE_M:
            data.xfrc_applied[cid] = 0.0
            return force

    data.xfrc_applied[cid] = 0.0
    return float("nan")  # never escaped within the ramp -- reported as unclear


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="write 01-torque-ceiling.csv")
    args = parser.parse_args()

    print(f"XC330-M288-T stall torque: {STALL_TORQUE_NM} N.m @ 5.0 V "
          f"(range {STALL_TORQUE_BY_VOLTAGE[3.7]}-{STALL_TORQUE_BY_VOLTAGE[6.0]} N.m "
          f"over the 3.7-6.0 V operating range)")
    print(f"LEAP paper measured pull-out force (real hand): {PAPER_PULLOUT_N} N\n")

    rows = []
    for depth in SQUEEZE_DEPTHS:
        for clamped in (False, True):
            model, data = load()
            if clamped:
                apply_clamp(model, STALL_TORQUE_NM)

            peak, hold_ctrl = run_grasp(model, data, depth)
            retained, n_contacts, speed = settle_and_check(model, data, hold_ctrl)
            pull = pullout_force(model, data, hold_ctrl) if retained else float("nan")

            names = actuator_names(model)
            over = peak > STALL_TORQUE_NM
            worst = int(np.argmax(peak))
            has_pull = pull == pull  # NaN check
            rows.append({
                "squeeze_depth_rad": depth,
                "torque_clamped": "yes" if clamped else "no (as shipped)",
                "peak_torque_nm": round(float(peak.max()), 4),
                "peak_torque_joint": names[worst],
                "mean_peak_torque_nm": round(float(peak.mean()), 4),
                "joints_over_stall": int(over.sum()),
                "peak_vs_stall_ratio": round(float(peak.max() / STALL_TORQUE_NM), 2),
                "grasp_retained": "yes" if retained else "no (cube ejected)",
                "cube_contacts": n_contacts,
                "cube_speed_ms": round(speed, 4),
                "pullout_force_n": round(pull, 2) if has_pull else "not grasped",
                "pullout_vs_paper_ratio": (
                    round(pull / PAPER_PULLOUT_N, 2) if has_pull else "not grasped"
                ),
            })

            tag = "clamped" if clamped else "shipped"
            held = "held " if retained else "EJECT"
            print(f"depth {depth:.1f} rad  [{tag:>7s}]  peak {peak.max():6.3f} N.m "
                  f"({peak.max()/STALL_TORQUE_NM:5.2f}x stall, {int(over.sum())}/16 joints over)  "
                  f"{held}  pull-out {rows[-1]['pullout_force_n']} N")

    print("\n--- reading this table")
    shipped = [r for r in rows if r["torque_clamped"].startswith("no")]
    clamped = [r for r in rows if r["torque_clamped"] == "yes"]
    print(f"  as shipped: peak torque {shipped[0]['peak_torque_nm']} -> "
          f"{shipped[-1]['peak_torque_nm']} N.m across the squeeze sweep")
    print(f"  clamped:    peak torque {clamped[0]['peak_torque_nm']} -> "
          f"{clamped[-1]['peak_torque_nm']} N.m (capped at {STALL_TORQUE_NM} by construction)")
    first_over = next((r for r in shipped if r["joints_over_stall"] > 0), None)
    if first_over:
        print(f"  the shipped model first exceeds the real servo's stall torque at "
              f"squeeze depth {first_over['squeeze_depth_rad']} rad")
    else:
        print("  the shipped model never exceeded stall torque in this sweep -- "
              "widen SQUEEZE_DEPTHS before drawing a conclusion")

    if args.csv:
        write_csv(DOCS_DIR / "01-torque-ceiling.csv", rows)


if __name__ == "__main__":
    main()
