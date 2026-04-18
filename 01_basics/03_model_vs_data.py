# 01_basics/03_model_vs_data.py
#
# WHAT: Explore the difference between MjModel (static) and MjData (dynamic).
# WHY:  MjModel and MjData are the two central objects in every MuJoCo program.
#       Knowing which fields live where saves you a lot of debugging time.
# RUN:  python 01_basics/03_model_vs_data.py

import mujoco
import numpy as np

MODEL_PATH = "models/arm2dof.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# MjModel — things that NEVER change during simulation
# ---------------------------------------------------------------------------
# These are set at load time and are read-only.
#
# TODO: Print the following model fields with descriptive labels:
#   - model.nq          → total position DOFs
#   - model.nv          → total velocity DOFs
#   - model.nu          → number of actuators
#   - model.nbody       → number of bodies
#   - model.opt.timestep → integration timestep
#   - model.opt.gravity  → gravity vector (3,)
print("=== MjModel (static) ===")
...

# ---------------------------------------------------------------------------
# MjData — things that CHANGE every step
# ---------------------------------------------------------------------------
# These arrays are updated by mj_step / mj_forward.
#
# TODO: Print these data fields BEFORE any simulation step:
#   - data.time     → current simulation time
#   - data.qpos     → joint positions  (model.nq,)
#   - data.qvel     → joint velocities (model.nv,)
#   - data.ctrl     → actuator control inputs (model.nu,)
print("\n=== MjData (before any step) ===")
...

# ---------------------------------------------------------------------------
# Mutating state
# ---------------------------------------------------------------------------
# You can set qpos/qvel directly — MuJoCo won't fight you.
# After changing them, call mj_forward to recompute derived quantities
# (body positions, sensor values, etc.) WITHOUT advancing time.
#
# TODO:
#   1. Set data.qpos[0] = 0.5   (rotate joint1 by 0.5 radians)
#   2. Call mujoco.mj_forward(model, data) to update derived quantities
#   3. Print data.qpos again — should show [0.5, 0.]
#   4. Print data.time — should still be 0 (mj_forward doesn't advance time)
print("\n=== After manually setting qpos[0] = 0.5 ===")
...

# ---------------------------------------------------------------------------
# Named access via model.body(), joint(), etc.
# ---------------------------------------------------------------------------
# Instead of indexing by integer, you can look things up by name.
#
# TODO: Use model.joint() to look up "joint1" and print its id and qposadr.
#       qposadr tells you which slot in data.qpos belongs to this joint.
#       Hint: mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "joint1")
print("\n=== Named lookups ===")
...

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Set data.qpos to all zeros and call mj_forward. Then check data.xpos
#    (body positions in world frame) — the arm should be fully extended.
# 2. Loop over range(model.nbody) and print model.body(i).name for each body.
# 3. Set data.ctrl[0] = 1.0 and run mj_step 100 times. Watch qpos change.
