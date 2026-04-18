# 01_basics/04_simulation_loop.py
#
# WHAT: Run a proper simulation loop and understand mj_step vs mj_forward.
# WHY:  The simulation loop is the heartbeat of any MuJoCo program.
#       Getting the loop right (timing, data collection, reset) is fundamental
#       before moving to control or RL.
# RUN:  python 01_basics/04_simulation_loop.py

import mujoco
import numpy as np

MODEL_PATH = "models/pendulum.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 1 — Set a non-trivial initial state
# ---------------------------------------------------------------------------
# Start the pendulum at 45 degrees (π/4 radians) from vertical.
#
# TODO:
#   1. Set data.qpos[0] = np.pi / 4
#   2. Call mujoco.mj_forward(model, data) to sync derived quantities
...

# ---------------------------------------------------------------------------
# STEP 2 — Run the loop and collect data
# ---------------------------------------------------------------------------
# We'll simulate for 3 seconds and record angle + angular velocity each step.
#
# Key functions:
#   mj_step(model, data)    → advance one timestep (collision + integration)
#   mj_forward(model, data) → recompute kinematics/sensors WITHOUT advancing time
#                             (use after manually setting qpos/qvel)
#
# TODO:
#   1. Compute how many steps fit in 3 seconds:
#      n_steps = int(3.0 / model.opt.timestep)
#   2. Allocate two arrays of shape (n_steps,) to store angle and ang_vel
#   3. Loop n_steps times:
#      a. Store data.qpos[0] and data.qvel[0] at the current index
#      b. Call mj_step
#   4. After the loop, print:
#      - Total simulated time (data.time)
#      - Max absolute angle reached during the swing
#      - Min and max angular velocity
n_steps = ...
angles  = ...
ang_vel = ...

for i in range(n_steps):
    # TODO: record and step
    ...

print(f"Simulated time      : {data.time:.3f} s")
print(f"Max |angle| reached : {np.max(np.abs(angles)):.4f} rad")
print(f"Vel range           : [{ang_vel.min():.4f}, {ang_vel.max():.4f}] rad/s")

# ---------------------------------------------------------------------------
# STEP 3 — Reset and repeat
# ---------------------------------------------------------------------------
# mj_resetData sets all of data back to defaults (qpos = model defaults, time = 0).
# This is equivalent to pressing "reset" — essential for RL episode resets.
#
# TODO:
#   1. Call mujoco.mj_resetData(model, data)
#   2. Print data.time and data.qpos — should be back to 0
print("\n=== After reset ===")
...

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Set initial angle to np.pi (upright) — does the pendulum fall? Which way?
# 2. Add damping: model.dof_damping[0] = 2.0 before the loop. Run again.
#    (Yes, you can edit model parameters at runtime — use carefully.)
# 3. Apply a constant control signal: data.ctrl[0] = 0.5 before each mj_step.
#    Watch how it affects the trajectory.
