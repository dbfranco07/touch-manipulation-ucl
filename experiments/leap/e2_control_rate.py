"""
E2 -- does the control rate the model assumes actually exist on the hardware?

The menagerie LEAP model integrates at 500 Hz and nothing stops you from writing
data.ctrl every single step. The real hand is 16 Dynamixel XC330 servos on one
RS485 chain behind a single U2D2 USB adapter, speaking Protocol 2.0 -- a
round-trip read+write of 16 servos does not happen at 500 Hz.

docs/hardware/hands.csv records LEAP's `control_freq_hz` as `unclear`, because no
source we could find states it. This experiment asks whether that `unclear` is a
harmless gap or a load-bearing one: hold the grasp fixed, vary only the rate at
which the controller is allowed to write, add realistic actuation latency, and see
whether the same commanded grasp still holds the cube.

Metrics per condition:
  * grasp retained after the squeeze settles
  * pull-out force (same simulated grip-strength test as E1)
  * RMS joint tracking error against the commanded target

Run with:
    uv run experiments/leap/e2_control_rate.py
    uv run experiments/leap/e2_control_rate.py --csv
"""

import argparse
from collections import deque

import mujoco
import numpy as np

from _common import DOCS_DIR, MODELS_DIR, build_ctrl_schedule, write_csv
from e1_torque_ceiling import (
    FLEXION_SUFFIXES,
    PAPER_PULLOUT_N,
    pullout_force,
    settle_and_check,
)
from _common import actuator_names

# Control rates to test, in Hz. 500 is the model's own integration rate (i.e. what
# an unthrottled sim loop gives you); the rest bracket what a USB Dynamixel chain
# plausibly sustains.
#
# 20 Hz is the rate the LEAP authors actually use: LEAP_Hand_Sim's
# cfg/task/LeapHandRot.yaml sets controlFrequencyInv: 6 against dt: 0.0083333,
# i.e. 120 Hz sim / 6 = 20 Hz control. That value is published in the released
# config but appears in no datasheet or paper table, which is why
# docs/hardware/hands.csv still records control_freq_hz as `unclear`. It is a
# 25x gap from the rate the menagerie model invites you to run at.
CONTROL_RATES_HZ = (500, 200, 100, 50, 30, 20)

# Actuation latency, in control periods. A real chain has serial round-trip delay
# plus servo-internal lag; 0 is the sim's implicit assumption.
LATENCIES = (0, 2)

# How long the hand is commanded to take to close. This turned out to be the
# variable that decides whether control rate matters at all: an open-loop
# quasi-static grasp is rate-insensitive by construction, because a zero-order
# hold on a slowly-varying target is nearly the target. A fast close is what a
# trained policy actually commands.
CLOSE_SECONDS = (1.0, 0.3, 0.1, 0.04)

# Fixed squeeze depth for this experiment. 0.3 rad is the deepest depth from E1
# that reliably retains the cube at 500 Hz, so any failure here is attributable to
# rate/latency rather than to over-squeezing.
SQUEEZE_DEPTH = 0.3


def run(model, data, rate_hz, latency_steps, close_seconds):
    names = actuator_names(model)
    flex = np.array([n.endswith(FLEXION_SUFFIXES) for n in names])
    lo, hi = model.actuator_ctrlrange[:, 0], model.actuator_ctrlrange[:, 1]

    schedule = build_ctrl_schedule(model, phase_seconds={"close": close_seconds})
    n = len(schedule)
    ramp = np.clip(np.linspace(-1.0, 2.0, n), 0.0, 1.0)[:, None]
    schedule = np.clip(schedule + ramp * SQUEEZE_DEPTH * flex[None, :], lo, hi)

    # How many sim steps pass between two controller writes.
    decimation = max(1, int(round(1.0 / (rate_hz * model.opt.timestep))))

    mujoco.mj_resetData(model, data)
    # Latency is expressed in control periods, so the buffer holds commands, not steps.
    pipeline = deque([schedule[0].copy()] * (latency_steps + 1), maxlen=latency_steps + 1)

    applied = schedule[0].copy()
    sq_err_sum = 0.0
    n_err = 0
    settle_steps = int(0.5 / model.opt.timestep)

    for i in range(n):
        if i % decimation == 0:
            pipeline.append(schedule[i].copy())
            applied = pipeline[0].copy()
        data.ctrl[:] = applied
        mujoco.mj_step(model, data)
        if i >= settle_steps:
            err = data.qpos[: model.nu] - schedule[i]
            sq_err_sum += float(np.sum(err**2))
            n_err += model.nu

    rms_err = float(np.sqrt(sq_err_sum / n_err)) if n_err else float("nan")
    return applied, rms_err, decimation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="write 02-control-rate.csv")
    args = parser.parse_args()

    print(f"squeeze depth fixed at {SQUEEZE_DEPTH} rad (deepest reliably-retained depth from E1)")
    print(f"model integrates at {1/mujoco.MjModel.from_xml_path(str(MODELS_DIR / 'leap_task_scene.xml')).opt.timestep:.0f} Hz\n")

    rows = []
    for close_seconds in CLOSE_SECONDS:
        print(f"\n--- close time {close_seconds}s "
              f"(~{0.85/close_seconds:.1f} rad/s commanded at the mcp joints)")
        for rate in CONTROL_RATES_HZ:
            for latency in LATENCIES:
                model = mujoco.MjModel.from_xml_path(str(MODELS_DIR / "leap_task_scene.xml"))
                data = mujoco.MjData(model)

                hold_ctrl, rms_err, decimation = run(model, data, rate, latency, close_seconds)
                retained, n_contacts, speed = settle_and_check(model, data, hold_ctrl)
                pull = pullout_force(model, data, hold_ctrl) if retained else float("nan")
                has_pull = pull == pull

                rows.append({
                    "close_seconds": close_seconds,
                    "control_rate_hz": rate,
                    "sim_steps_per_command": decimation,
                    "latency_control_steps": latency,
                    "latency_ms": round(1000 * latency / rate, 2),
                    "grasp_retained": "yes" if retained else "no",
                    "cube_contacts": n_contacts,
                    "pullout_force_n": round(pull, 2) if has_pull else "not grasped",
                    "pullout_vs_paper_ratio": (
                        round(pull / PAPER_PULLOUT_N, 2) if has_pull else "not grasped"
                    ),
                    "rms_tracking_error_rad": round(rms_err, 5),
                })
                print(f"  {rate:4d} Hz  latency {latency} ({rows[-1]['latency_ms']:5.2f} ms)  "
                      f"retained {'yes' if retained else ' no'}  "
                      f"pull-out {str(rows[-1]['pullout_force_n']):>12s}  "
                      f"rms err {rms_err:.5f} rad")

    print("\n--- reading this table")
    for close_seconds in CLOSE_SECONDS:
        group = [r for r in rows if r["close_seconds"] == close_seconds]
        lost = sum(1 for r in group if r["grasp_retained"] == "no")
        errs = [r["rms_tracking_error_rad"] for r in group]
        print(f"  close {close_seconds:4.2f}s: {lost}/{len(group)} conditions lost the cube; "
              f"rms tracking error {min(errs):.4f} -> {max(errs):.4f} rad across rate/latency")

    if all(r["grasp_retained"] == "yes" for r in rows):
        print("\n  NOTE: no condition lost the cube. Control rate does not discriminate "
              "on an open-loop grasp; report the tracking-error spread, not a success rate.")

    # The headline is not the success rate -- it is that a metric everyone reports
    # (grip strength) moves by this much under timing choices nobody reports.
    pulls = [r["pullout_force_n"] for r in rows if r["pullout_force_n"] != "not grasped"]
    if pulls:
        print(f"\n  pull-out force across all {len(pulls)} succeeding conditions: "
              f"{min(pulls):.2f} - {max(pulls):.2f} N ({max(pulls)/min(pulls):.2f}x spread)")
        print(f"  every one of those conditions would be reported as 'grasp succeeded'.")
        print(f"  for reference the LEAP paper reports a single figure: {PAPER_PULLOUT_N} N")

    if args.csv:
        write_csv(DOCS_DIR / "02-control-rate.csv", rows)


if __name__ == "__main__":
    main()
