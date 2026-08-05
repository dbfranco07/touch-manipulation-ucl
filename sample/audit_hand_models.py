"""
Audit the dexterous hand models bundled in mujoco_menagerie.

Loads each hand MJCF and dumps the properties we need to compare against the
manufacturer datasheets: joint counts and limits, actuator counts / control and
force ranges / transmission type, whether tendon coupling is modeled at all, and
the contact parameters on the fingertip geoms.

The point is the gap between these numbers and the real hardware. A hand whose
MJCF has one actuator per joint, no tendons, and default friction is *not* the
hand you buy -- and that gap is a large part of why sim-to-real is hard for
hands. This script produces the raw table for that section of the survey; filling
in the datasheet column is manual.

Run with:
    uv run sample/audit_hand_models.py
    uv run sample/audit_hand_models.py --csv docs/survey/sim_fidelity.csv
"""

import argparse
import csv
from pathlib import Path

import mujoco
import numpy as np

MENAGERIE = Path(__file__).resolve().parent.parent / "mujoco_menagerie"

# The dexterous hands, plus the two parallel grippers as a deliberate baseline --
# part of the survey's question is how far 1 actuated DoF actually gets you.
MODELS = {
    "leap_hand": "leap_hand/right_hand.xml",
    "shadow_hand": "shadow_hand/right_hand.xml",
    "wonik_allegro": "wonik_allegro/right_hand.xml",
    "shadow_dexee": "shadow_dexee/shadow_dexee.xml",
    "tetheria_aero_hand": "tetheria_aero_hand_open/right_hand.xml",
    "robotiq_2f85": "robotiq_2f85/2f85.xml",
    "panda_hand": "franka_emika_panda/hand.xml",
}

# mjtTrn enum -> readable name. The transmission type is the thing that tells us
# whether underactuation/tendon coupling is modeled or quietly ignored.
TRN_NAMES = {
    mujoco.mjtTrn.mjTRN_JOINT: "joint",
    mujoco.mjtTrn.mjTRN_JOINTINPARENT: "jointinparent",
    mujoco.mjtTrn.mjTRN_TENDON: "tendon",
    mujoco.mjtTrn.mjTRN_SLIDERCRANK: "slidercrank",
    mujoco.mjtTrn.mjTRN_SITE: "site",
    mujoco.mjtTrn.mjTRN_BODY: "body",
}

# MuJoCo's compiler defaults. Geoms left at these values were almost certainly
# never tuned against real contact behaviour, which is exactly what we want to
# count.
DEFAULT_SLIDING_FRICTION = 1.0
DEFAULT_SOLREF = (0.02, 1.0)


def audit(name, xml_path):
    model = mujoco.MjModel.from_xml_path(str(xml_path))

    # Hinge and slide joints are the actuatable DoF; free/ball joints are the
    # floating base or wrist and would inflate the count misleadingly.
    joint_types = model.jnt_type[: model.njnt]
    n_hinge = int(np.sum(joint_types == mujoco.mjtJoint.mjJNT_HINGE))
    n_slide = int(np.sum(joint_types == mujoco.mjtJoint.mjJNT_SLIDE))
    n_dof = n_hinge + n_slide

    limited = model.jnt_limited[: model.njnt].astype(bool)
    n_unlimited = int(np.sum(~limited))

    # Joint range, in degrees, summed over hinges -- a crude but comparable
    # measure of how much workspace the model actually allows.
    hinge_limited = limited & (joint_types == mujoco.mjtJoint.mjJNT_HINGE)
    hinge_ranges = model.jnt_range[hinge_limited]
    total_hinge_range_deg = float(np.degrees(np.sum(hinge_ranges[:, 1] - hinge_ranges[:, 0])))

    trn_types = model.actuator_trntype[: model.nu]
    trn_counts = {}
    for t in trn_types:
        label = TRN_NAMES.get(mujoco.mjtTrn(t), str(t))
        trn_counts[label] = trn_counts.get(label, 0) + 1

    # forcerange is what a real actuator's torque limit maps to. Unlimited force
    # means the policy can command torques the hardware cannot produce -- one of
    # the most common and most consequential modeling shortcuts.
    forcelimited = model.actuator_forcelimited[: model.nu].astype(bool)
    n_force_unlimited = int(np.sum(~forcelimited))
    if np.any(forcelimited):
        fr = model.actuator_forcerange[forcelimited]
        force_range = f"{fr[:, 0].min():.2f}..{fr[:, 1].max():.2f}"
    else:
        force_range = "unlimited"

    # Tendons are how underactuation is expressed in MJCF. Zero tendons on a
    # tendon-driven hand means the coupling is not modeled.
    n_tendon = int(model.ntendon)
    n_tendon_limited = int(np.sum(model.tendon_limited[:n_tendon].astype(bool))) if n_tendon else 0

    # Equality constraints are the other way coupling gets expressed.
    n_equality = int(model.neq)

    # Contact parameters. Count geoms still sitting on MuJoCo's defaults.
    frictions = model.geom_friction[: model.ngeom]
    n_default_friction = int(np.sum(np.isclose(frictions[:, 0], DEFAULT_SLIDING_FRICTION)))
    solrefs = model.geom_solref[: model.ngeom]
    n_default_solref = int(
        np.sum(np.all(np.isclose(solrefs, np.array(DEFAULT_SOLREF)), axis=1))
    )

    n_touch_sensors = int(
        np.sum(model.sensor_type[: model.nsensor] == mujoco.mjtSensor.mjSENS_TOUCH)
    )

    return {
        "model": name,
        "n_dof": n_dof,
        "n_hinge": n_hinge,
        "n_slide": n_slide,
        "n_actuators": int(model.nu),
        "underactuated": "yes" if model.nu < n_dof else "no",
        "transmissions": ",".join(f"{k}:{v}" for k, v in sorted(trn_counts.items())),
        "n_tendons": n_tendon,
        "n_tendons_limited": n_tendon_limited,
        "n_equality_constraints": n_equality,
        "joints_unlimited": n_unlimited,
        "total_hinge_range_deg": round(total_hinge_range_deg, 1),
        "actuator_force_range": force_range,
        "actuators_force_unlimited": n_force_unlimited,
        "n_geoms": int(model.ngeom),
        "geoms_default_friction": n_default_friction,
        "geoms_default_solref": n_default_solref,
        "n_touch_sensors": n_touch_sensors,
        "timestep": float(model.opt.timestep),
        "solver_iterations": int(model.opt.iterations),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="also write the table to this csv path")
    args = parser.parse_args()

    rows = []
    for name, rel_path in MODELS.items():
        xml_path = MENAGERIE / rel_path
        if not xml_path.exists():
            print(f"skipping {name}: {xml_path} not found")
            continue
        try:
            rows.append(audit(name, xml_path))
        except Exception as exc:  # a model that will not even compile is itself a finding
            print(f"skipping {name}: failed to load ({exc})")

    if not rows:
        print("no models audited")
        return

    # Print transposed -- one block per model reads far better in a terminal than
    # a 20-column table.
    for row in rows:
        print(f"\n=== {row['model']}")
        for key, value in row.items():
            if key != "model":
                print(f"  {key:26s} {value}")

    print("\n--- summary")
    header = f"{'model':22s} {'dof':>4s} {'act':>4s} {'tendons':>8s} {'touch':>6s} {'underact':>9s}"
    print(header)
    for row in rows:
        print(
            f"{row['model']:22s} {row['n_dof']:4d} {row['n_actuators']:4d} "
            f"{row['n_tendons']:8d} {row['n_touch_sensors']:6d} {row['underactuated']:>9s}"
        )

    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        print(f"\nwrote {len(rows)} rows to {args.csv}")


if __name__ == "__main__":
    main()
