# 04_sensing/01_state_readout.py
#
# WHAT: Read every useful state quantity from MjData after a simulation step.
# WHY:  Knowing exactly where to find position, velocity, and Cartesian body
#       data is essential for writing observers, reward functions, and loggers.
# RUN:  python 04_sensing/01_state_readout.py

import mujoco
import numpy as np

MODEL_PATH = "models/arm2dof.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# Set a non-trivial configuration and compute kinematics
data.qpos[:] = [0.5, -0.3]
mujoco.mj_forward(model, data)

# ---------------------------------------------------------------------------
# JOINT SPACE — q, q_dot
# ---------------------------------------------------------------------------
# TODO: Print data.qpos and data.qvel with labels.
#       These are the generalized coordinates (joint angles for revolute joints).
print("=== Joint space ===")
...

# ---------------------------------------------------------------------------
# CARTESIAN SPACE — body positions and orientations
# ---------------------------------------------------------------------------
# data.xpos  shape (nbody, 3):   world-frame position of each body's origin
# data.xmat  shape (nbody, 9):   world-frame rotation matrix (row-major, flatten)
# data.xquat shape (nbody, 4):   world-frame quaternion [w, x, y, z]
#
# Body index 0 is always the worldbody (fixed at origin).
# Bodies are numbered in the order they appear in the XML.
#
# TODO:
#   1. Print model.nbody to see how many bodies exist
#   2. For each body index i in range(model.nbody):
#      - Get the body name:      model.body(i).name
#      - Get its position:       data.xpos[i]
#      - Print both on one line
print("\n=== Body Cartesian positions ===")
...

# ---------------------------------------------------------------------------
# SITE POSITIONS — named points of interest
# ---------------------------------------------------------------------------
# Sites are lightweight markers defined in the XML (no mass, no collision).
# The end-effector "ee" and "target" in arm2dof.xml are sites.
#
# data.site_xpos  shape (nsite, 3): world-frame position of each site
#
# TODO:
#   1. Print model.nsite
#   2. For each site index i in range(model.nsite):
#      - Get name:     model.site(i).name
#      - Get position: data.site_xpos[i]
print("\n=== Site positions ===")
...

# ---------------------------------------------------------------------------
# VELOCITIES IN CARTESIAN SPACE
# ---------------------------------------------------------------------------
# data.qvel gives joint velocities. For Cartesian body velocity, use:
#   mujoco.mj_objectVelocity(model, data, objtype, objid, vel, local_frame)
# where vel is a (6,) array: [ang_vel(3), lin_vel(3)]
#
# TODO:
#   1. Set data.qvel[:] = [1.0, 0.5] and call mj_forward
#   2. Allocate vel = np.zeros(6)
#   3. Call mj_objectVelocity for the "link2" body (use mj_name2id to get its id)
#      local_frame=0 means world frame
#   4. Print vel[:3] (angular) and vel[3:] (linear)
data.qvel[:] = [1.0, 0.5]
mujoco.mj_forward(model, data)
print("\n=== Link2 Cartesian velocity ===")
...

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Compute the end-effector position using forward kinematics manually:
#    Using q1, q2, link lengths L1=0.4, L2=0.3:
#    ee_x = L1*cos(q1) + L2*cos(q1+q2)
#    ee_y = L1*sin(q1) + L2*sin(q1+q2)
#    Compare to data.site_xpos for the "ee" site.
# 2. Change qpos to different values and watch xpos update after mj_forward.
# 3. Print data.xmat[i].reshape(3,3) — that's the rotation matrix for body i.
