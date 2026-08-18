"""
E3 -- how much does a tactile result depend on the tactile model nobody publishes?

The LEAP Hand has no tactile sensing (docs/hardware/_raw/leap-hand.md:
tactile_present = no; the paper lists it as future work). The menagerie model has
no touch sensors and, as e0_drive.py reports, not even a single <site> to attach
one to. Neither does any other hand in docs/survey/sim_fidelity.csv.

So every tactile-manipulation result obtained in MuJoCo rests on a sensor model
the authors wrote themselves. MuJoCo's mjSENS_TOUCH sums the normal forces of all
contacts falling inside a site's volume, which makes the reading a direct function
of choices an author makes by eye and essentially never reports:

  * which links are instrumented (the `tactile_coverage` column of hands.csv)
  * how big each sensitive patch is
  * the contact stiffness of the geoms being touched

This script generates those sites, sweeps the choices, and runs the *identical*
scripted grasp for each. Crucially it also computes a sensor-independent ground
truth -- the total normal force between cube and hand, straight out of the contact
solver -- so each configuration can be scored on what fraction of the real contact
force its sensors actually saw.

The coverage classes use the survey's own vocabulary (docs/survey/coding-schema.md:
`fingertip` / `fingertip+phalanx` / `full-hand`), because the headline number this
produces is about that column: 11 of the 25 hands in hands.csv are fingertip-only,
and only 3 are full-hand.

Run with:
    uv run experiments/leap/e3_touch_sensitivity.py
    uv run experiments/leap/e3_touch_sensitivity.py --csv
"""

import argparse
import xml.etree.ElementTree as ET

import mujoco
import numpy as np

from _common import (
    DOCS_DIR,
    LEAP_DIR,
    MODELS_DIR,
    actuator_names,
    build_ctrl_schedule,
    write_csv,
)
from e1_torque_ceiling import FLEXION_SUFFIXES

# Link groups, following right_hand.xml's naming: bs = base, px = proximal,
# md = medial, ds = distal (fingertip); the thumb uses mp/bs/px/ds.
FINGERTIP_BODIES = ("if_ds", "mf_ds", "rf_ds", "th_ds")
PHALANX_BODIES = ("if_px", "if_md", "mf_px", "mf_md", "rf_px", "rf_md", "th_bs", "th_px")
BASE_BODIES = ("if_bs", "mf_bs", "rf_bs", "th_mp", "palm")

# Keyed by the survey's own tactile_coverage vocabulary.
COVERAGE_CLASSES = {
    "fingertip": FINGERTIP_BODIES,
    "fingertip+phalanx": FINGERTIP_BODIES + PHALANX_BODIES,
    "full-hand": FINGERTIP_BODIES + PHALANX_BODIES + BASE_BODIES,
}

# MuJoCo's compiler default, i.e. what you get if you say nothing about contact
# stiffness. The LEAP model overrides it with solref="0.0001 1".
MUJOCO_DEFAULT_SOLREF = "0.02 1"
LEAP_SHIPPED_SOLREF = "0.0001 1"

# Site radius is expressed as a multiple of the radius of the collision geom the
# site sits on, not as an absolute size. mjSENS_TOUCH only counts contacts falling
# *inside* the site volume, so a site smaller than its own geom reads zero no
# matter how hard the finger is pressed -- an absolute-size sweep would mostly be
# measuring that mistake rather than a modelling choice. A scale of 1.0 is the
# smallest sphere that encloses the geom; anything larger is padding, which is
# what a real compliant sensor skin arguably is.
SITE_SCALES = (1.0, 1.5, 2.5)

# Each entry is one plausible, defensible way to instrument the hand. None is
# wrong, and no LEAP-based paper we have coded states which it used.
CONFIGS = (
    {"coverage": "fingertip", "scale": 1.0, "solref": None},
    {"coverage": "fingertip", "scale": 1.5, "solref": None},
    {"coverage": "fingertip", "scale": 2.5, "solref": None},
    {"coverage": "fingertip+phalanx", "scale": 1.0, "solref": None},
    {"coverage": "fingertip+phalanx", "scale": 1.5, "solref": None},
    {"coverage": "full-hand", "scale": 1.0, "solref": None},
    {"coverage": "full-hand", "scale": 1.5, "solref": None},
    {"coverage": "full-hand", "scale": 1.5, "solref": MUJOCO_DEFAULT_SOLREF},
)

SQUEEZE_DEPTH = 0.3  # a depth E1 showed reliably retains the cube


def geom_radii():
    """Bounding radius of every geom in the stock hand, by name.

    Read off a compiled model rather than parsed from XML because the fingertip
    geoms are meshes with no `size` attribute -- their extent only exists after
    the compiler has loaded the .obj.
    """
    model = mujoco.MjModel.from_xml_path(str(LEAP_DIR / "right_hand.xml"))
    return {
        mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_GEOM, i): float(model.geom_rbound[i])
        for i in range(model.ngeom)
    }


def generate_touch_hand(coverage, scale, solref, out_path, radii):
    """Write a copy of the menagerie LEAP hand with touch sensors on the given links.

    Sites are placed at the centre of every collision geom on the instrumented
    bodies, rather than at hand-typed coordinates. An earlier version of this
    script used typed pad centres and silently missed the thumb pad by 2.5 cm,
    reporting a confident 0.000 N -- which is a fair illustration of how easily an
    unvalidated sensor model produces a publishable-looking number.

    The menagerie file itself is never modified; this reads it and writes a new one.
    """
    tree = ET.parse(LEAP_DIR / "right_hand.xml")
    root = tree.getroot()
    root.set("model", "leap_rh_touch")

    bodies = {b.get("name"): b for b in root.iter("body")}
    sensor_el = root.find("sensor")
    if sensor_el is None:
        sensor_el = ET.SubElement(root, "sensor")

    site_names = []
    for body_name in COVERAGE_CLASSES[coverage]:
        body = bodies[body_name]
        # Direct children only: a geom on a child body belongs to that link.
        geoms = [
            g for g in body.findall("geom")
            if "_collision" in (g.get("name") or "") or (g.get("name") or "").endswith("_tip")
        ]
        for k, geom in enumerate(geoms):
            name = f"{body_name}_touch_{k}"
            radius = scale * radii.get(geom.get("name"), 0.01)
            ET.SubElement(body, "site", {
                "name": name,
                "type": "sphere",
                "size": f"{radius:.5f}",
                "pos": geom.get("pos", "0 0 0"),
                "group": "3",  # keep sites out of the default render
                "rgba": "0 1 0 0.3",
            })
            site_names.append(name)

    for name in site_names:
        ET.SubElement(sensor_el, "touch", {"name": f"{name}_sensor", "site": name})

    if solref is not None:
        for geom in root.iter("geom"):
            gname = geom.get("name") or ""
            if "_collision" in gname or gname.endswith("_tip"):
                geom.set("solref", solref)

    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="unicode", xml_declaration=False)
    return site_names


def true_contact_force(model, data, cube_geom):
    """Total normal force between the cube and the hand, from the contact solver.

    This is the quantity a tactile sensor is trying to observe, and it exists
    whether or not anyone models a sensor -- so it is the reference against which
    each sensor configuration can be scored.
    """
    total = 0.0
    buf = np.zeros(6)
    for i in range(data.ncon):
        c = data.contact[i]
        if cube_geom not in (c.geom1, c.geom2):
            continue
        mujoco.mj_contactForce(model, data, i, buf)
        total += abs(float(buf[0]))  # buf[0] is the normal component
    return total


def run_grasp_logging_touch(model, data):
    """Run the standard scripted grasp, logging touch sensors and ground truth."""
    names = actuator_names(model)
    flex = np.array([n.endswith(FLEXION_SUFFIXES) for n in names])
    lo, hi = model.actuator_ctrlrange[:, 0], model.actuator_ctrlrange[:, 1]

    schedule = build_ctrl_schedule(model)
    n = len(schedule)
    ramp = np.clip(np.linspace(-1.0, 2.0, n), 0.0, 1.0)[:, None]
    schedule = np.clip(schedule + ramp * SQUEEZE_DEPTH * flex[None, :], lo, hi)

    addrs = [
        model.sensor_adr[i] for i in range(model.nsensor)
        if model.sensor_type[i] == mujoco.mjtSensor.mjSENS_TOUCH
    ]
    cube_geom = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_GEOM, "cube")

    mujoco.mj_resetData(model, data)
    sensed = np.zeros((n, len(addrs)))
    truth = np.zeros(n)
    for i, ctrl in enumerate(schedule):
        data.ctrl[:] = ctrl
        mujoco.mj_step(model, data)
        sensed[i] = data.sensordata[addrs]
        truth[i] = true_contact_force(model, data, cube_geom)
    return sensed, truth


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="write 03-touch-sensitivity.csv")
    args = parser.parse_args()

    print("The menagerie LEAP model has 0 touch sensors and 0 sites. Every sensed")
    print("number below comes from a sensor this script invented, exactly as a paper")
    print("would. The ground-truth column does not depend on any sensor model.\n")

    radii = geom_radii()
    rows = []
    for cfg in CONFIGS:
        generate_touch_hand(
            cfg["coverage"], cfg["scale"], cfg["solref"],
            MODELS_DIR / "leap_touch.xml", radii,
        )
        model = mujoco.MjModel.from_xml_path(str(MODELS_DIR / "leap_touch_scene.xml"))
        data = mujoco.MjData(model)

        sensed, truth = run_grasp_logging_touch(model, data)
        total = sensed.sum(axis=1)
        in_contact = truth > 1e-6
        # Fraction of the true contact force this sensor layout actually observed,
        # averaged over the steps where there was something to observe.
        captured = (
            float(np.mean(np.clip(total[in_contact] / truth[in_contact], 0, None)))
            if in_contact.any() else 0.0
        )

        rows.append({
            "coverage": cfg["coverage"],
            "site_scale_x_geom": cfg["scale"],
            "fingertip_solref": cfg["solref"] or f"{LEAP_SHIPPED_SOLREF} (as shipped)",
            "n_touch_sensors": sensed.shape[1],
            "sensors_ever_triggered": int(np.sum(sensed.max(axis=0) > 1e-6)),
            "peak_sensed_n": round(float(total.max()), 3),
            "mean_sensed_n": round(float(total[in_contact].mean()) if in_contact.any() else 0.0, 3),
            "peak_true_contact_n": round(float(truth.max()), 3),
            "mean_true_contact_n": round(float(truth[in_contact].mean()) if in_contact.any() else 0.0, 3),
            "captured_fraction": round(captured, 3),
            "contact_duty_pct": round(100 * float(in_contact.mean()), 1),
        })
        r = rows[-1]
        print(f"{r['coverage']:<18s} scale={r['site_scale_x_geom']:.1f}  "
              f"{r['n_touch_sensors']:3d} sensors ({r['sensors_ever_triggered']:2d} fired)  "
              f"sensed peak {r['peak_sensed_n']:8.3f} N   true peak {r['peak_true_contact_n']:8.3f} N   "
              f"captured {100*r['captured_fraction']:6.1f}%")

    print("\n--- reading this table")
    print("  identical grasp, identical object, identical contact geometry;")
    print("  only the (unreported) sensor model differs.\n")

    by_cov = {}
    for r in rows:
        by_cov.setdefault(r["coverage"], []).append(r["captured_fraction"])
    for cov, fracs in by_cov.items():
        n_hands = {"fingertip": 11, "fingertip+phalanx": 2, "full-hand": 3}.get(cov, "?")
        print(f"  {cov:<18s} captures {100*min(fracs):5.1f}-{100*max(fracs):5.1f}% of true "
              f"contact force   ({n_hands} of 25 hands in hands.csv use this coverage)")

    peaks = [r["peak_sensed_n"] for r in rows if r["peak_sensed_n"] > 0]
    if peaks:
        print(f"\n  peak sensed force across configurations: {min(peaks):.3f} - {max(peaks):.3f} N "
              f"({max(peaks)/min(peaks):.1f}x spread)")
    truths = {r["peak_true_contact_n"] for r in rows if r["fingertip_solref"].endswith("(as shipped)")}
    print(f"  peak TRUE contact force is {truths} N -- the physics did not change; the reading did.")

    # Leave the committed file holding a documented default rather than whichever
    # configuration happened to run last.
    default = CONFIGS[1]
    generate_touch_hand(
        default["coverage"], default["scale"], default["solref"],
        MODELS_DIR / "leap_touch.xml", radii,
    )
    print(f"\nmodels/leap_touch.xml regenerated with the default config "
          f"({default['coverage']}, scale={default['scale']})")

    if args.csv:
        write_csv(DOCS_DIR / "03-touch-sensitivity.csv", rows)


if __name__ == "__main__":
    main()
