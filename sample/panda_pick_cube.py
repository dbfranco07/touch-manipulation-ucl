"""
Minimal robosuite example: a Franka Emika Panda picks a cube up from a
fixed starting point on the table and places it at a nearby point.

Instead of training a policy, this script drives the robot through a
hand-coded waypoint sequence (hover above cube -> descend -> grasp ->
lift -> move sideways -> lower -> release) using the default OSC_POSE
controller, which takes delta end-effector pose + gripper commands. It
is meant purely to show how a robosuite env/action loop is structured.

The rollout is rendered offscreen and saved as a GIF to
assets/samples/panda_pick_cube.gif.

Run with:
    uv run sample/panda_pick_cube.py
"""

from pathlib import Path

import imageio
import numpy as np
import robosuite as suite
from robosuite.utils.placement_samplers import UniformRandomSampler

# Where the cube starts, relative to the table center (x, y), in meters.
CUBE_START_XY = (0.05, -0.05)
# Where to place the cube after picking it up, relative to the table
# center (x, y), in meters. Kept close to the start point since this is
# just a "move it over a little" demo.
PLACE_XY = (-0.05, 0.10)

# Gains for turning a position error into a bounded OSC_POSE action.
# OSC_POSE actions are [dx, dy, dz, d_ax, d_ay, d_az, gripper] in [-1, 1].
POS_GAIN = 5.0
MAX_STEP = 20.0
POS_TOL = 0.0001  # meters, how close before we call a waypoint "reached"
SPEED_SCALE = 0.35  # scales down every commanded action to slow the motion down

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
GIF_PATH = ASSETS_DIR / "samples" / "panda_pick_cube.gif"
CAMERA_NAME = "frontview"
CAMERA_SIZE = 224
GIF_FPS = 12
FRAME_SKIP = 5  # only keep every Nth simulation frame, to keep the gif small
GIF_PALETTE_SIZE = 64


def move_to(env, obs, target_pos, gripper_action, frames, step_count, max_steps=200):
    """Step the env, closed-loop, until the eef reaches target_pos (or times out)."""
    for _ in range(max_steps):
        eef_pos = obs["robot0_eef_pos"]
        error = target_pos - eef_pos

        if np.linalg.norm(error) < POS_TOL:
            break

        delta = np.clip(error * POS_GAIN, -MAX_STEP, MAX_STEP) * SPEED_SCALE
        action = np.zeros(7)
        action[:3] = delta
        action[6] = gripper_action

        obs, reward, done, info = env.step(action)
        step_count[0] += 1
        if step_count[0] % FRAME_SKIP == 0:
            frames.append(capture_frame(env))

    return obs


def hold(env, obs, gripper_action, num_steps, frames, step_count):
    action = np.array([0, 0, 0, 0, 0, 0, gripper_action])
    for _ in range(num_steps):
        obs, reward, done, info = env.step(action)
        step_count[0] += 1
        if step_count[0] % FRAME_SKIP == 0:
            frames.append(capture_frame(env))
    return obs


def capture_frame(env):
    # MuJoCo offscreen renders are upside down, hence the flip.
    return env.sim.render(camera_name=CAMERA_NAME, height=CAMERA_SIZE, width=CAMERA_SIZE)[::-1]


def main():
    # Pin the cube to a single, known starting point instead of sampling
    # it randomly every reset.
    # Matches Lift's own default table_offset -- see lift.py's
    # `self.table_offset = np.array((0, 0, 0.8))`. Our sampler needs the
    # same reference point, otherwise the cube spawns at world-origin
    # height instead of on the table.
    table_offset = (0, 0, 0.8)
    placement_initializer = UniformRandomSampler(
        name="ObjectSampler",
        x_range=[CUBE_START_XY[0], CUBE_START_XY[0]],
        y_range=[CUBE_START_XY[1], CUBE_START_XY[1]],
        rotation=0.0,
        ensure_object_boundary_in_range=False,
        ensure_valid_placement=True,
        reference_pos=table_offset,
        z_offset=0.01,
    )

    env = suite.make(
        env_name="Lift",
        robots="Panda",
        placement_initializer=placement_initializer,
        has_renderer=False,
        has_offscreen_renderer=True,
        use_camera_obs=False,
        control_freq=20,
        horizon=2000,
        ignore_done=True,
    )

    obs = env.reset()
    frames = [capture_frame(env)]
    step_count = [0]

    cube_pos = obs["cube_pos"]
    table_z = cube_pos[2]

    above_cube = cube_pos + np.array([0, 0, 0.10])
    grasp_pos = cube_pos + np.array([0, 0, 0.01])
    lift_pos = grasp_pos + np.array([0, 0, 0.20])
    place_xy = np.array(
        [
            cube_pos[0] + (PLACE_XY[0] - CUBE_START_XY[0]),
            cube_pos[1] + (PLACE_XY[1] - CUBE_START_XY[1]),
        ]
    )
    above_place = np.array([place_xy[0], place_xy[1], lift_pos[2]])
    place_pos = np.array([place_xy[0], place_xy[1], table_z + 0.01])

    OPEN, CLOSE = -1.0, 1.0

    print("1/6: moving above cube")
    obs = move_to(env, obs, above_cube, gripper_action=OPEN, frames=frames, step_count=step_count)

    print("2/6: descending to grasp")
    obs = move_to(env, obs, grasp_pos, gripper_action=OPEN, frames=frames, step_count=step_count)

    print("3/6: closing gripper")
    obs = hold(env, obs, gripper_action=CLOSE, num_steps=20, frames=frames, step_count=step_count)

    print("4/6: lifting")
    obs = move_to(env, obs, lift_pos, gripper_action=CLOSE, frames=frames, step_count=step_count)

    print("5/6: moving sideways to the new point")
    obs = move_to(env, obs, above_place, gripper_action=CLOSE, frames=frames, step_count=step_count)

    print("6/6: lowering and releasing")
    obs = move_to(env, obs, place_pos, gripper_action=CLOSE, frames=frames, step_count=step_count)
    obs = hold(env, obs, gripper_action=OPEN, num_steps=20, frames=frames, step_count=step_count)

    final_cube_pos = obs["cube_pos"]
    print(f"cube moved from {cube_pos.round(3)} to {final_cube_pos.round(3)}")

    GIF_PATH.parent.mkdir(parents=True, exist_ok=True)
    imageio.mimsave(GIF_PATH, frames, fps=GIF_FPS, palettesize=GIF_PALETTE_SIZE, subrectangles=True)
    print(f"saved gif with {len(frames)} frames to {GIF_PATH}")

    env.close()


if __name__ == "__main__":
    main()
