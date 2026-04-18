# 03_control/03_trajectory.py
#
# WHAT: Drive the arm end-effector along a planned joint-space trajectory.
# WHY:  Most robot tasks involve moving from A to B smoothly, not just holding
#       a setpoint. This introduces trajectory generation and the concept of
#       tracking error vs. regulation error.
# RUN:  python 03_control/03_trajectory.py

import mujoco
import mujoco.viewer
import numpy as np

MODEL_PATH = "models/arm2dof.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 1 — Generate a smooth joint trajectory
# ---------------------------------------------------------------------------
# We'll move joint1 from 0 → 1.2 rad and joint2 from 0 → -0.8 rad over 3 seconds.
# Use a minimum-jerk (5th-order polynomial) profile — smooth start/stop.
#
# Minimum-jerk formula for s ∈ [0, 1]:
#   s_smooth = 10*s^3 - 15*s^4 + 6*s^5
# where s = t / T (normalized time).
#
# TODO:
#   1. Set T = 3.0 (duration in seconds)
#   2. Define start = [0.0, 0.0] and goal = [1.2, -0.8]
#   3. Compute n_steps = int(T / model.opt.timestep)
#   4. For each step i, compute:
#      s = (i * model.opt.timestep) / T   (clamped to [0,1])
#      s_smooth = 10*s**3 - 15*s**4 + 6*s**5
#      q_target[i] = start + s_smooth * (goal - start)
#   5. Store as a (n_steps, 2) numpy array called `q_traj`

T       = 3.0
start   = np.array([0.0,  0.0])
goal    = np.array([1.2, -0.8])
n_steps = int(T / model.opt.timestep)
q_traj  = np.zeros((n_steps, 2))

for i in range(n_steps):
    # TODO: compute s, s_smooth, and fill q_traj[i]
    ...

print(f"Trajectory: {n_steps} steps over {T}s")
print(f"q_traj[0]  = {q_traj[0]}")
print(f"q_traj[-1] = {q_traj[-1]}")

# ---------------------------------------------------------------------------
# STEP 2 — PD tracking controller
# ---------------------------------------------------------------------------
# Same PD formula as before, but now q_target changes every step.
# You'll need separate Kp and Kd for each joint.
#
# TODO: Set gains. Suggested start: Kp=[30, 20], Kd=[3, 2]
Kp = np.array([...])
Kd = np.array([...])

# ---------------------------------------------------------------------------
# STEP 3 — Run the tracking loop
# ---------------------------------------------------------------------------
# TODO:
#   1. Reset data
#   2. For each step i:
#      a. Read current q = data.qpos[:2] and q_dot = data.qvel[:2]
#      b. Compute error = q - q_traj[i]
#      c. Compute u = -Kp * error - Kd * q_dot  (element-wise)
#      d. Clip each channel to its actuator limit
#      e. Write to data.ctrl[:2] and call mj_step
#      f. Record tracking error magnitude
mujoco.mj_resetData(model, data)
tracking_errors = np.zeros(n_steps)

for i in range(n_steps):
    q     = data.qpos[:2]
    q_dot = data.qvel[:2]

    # TODO: compute u and apply
    ...

    tracking_errors[i] = np.linalg.norm(data.qpos[:2] - q_traj[i])
    mujoco.mj_step(model, data)

print(f"\nMean tracking error : {tracking_errors.mean():.5f} rad")
print(f"Max  tracking error : {tracking_errors.max():.5f} rad")

# ---------------------------------------------------------------------------
# STEP 4 (optional) — Visualize
# ---------------------------------------------------------------------------
# TODO (optional): Rerun the loop inside a viewer context (same pattern as
#   02_visualization/01_passive_viewer.py). Watch the arm sweep through the trajectory.

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Reduce T to 0.5 seconds — the trajectory is much faster. Do the gains still work?
# 2. Try a circular trajectory in joint space:
#    q_traj[i] = [0.6*np.sin(2*np.pi*t/T), 0.4*np.cos(2*np.pi*t/T)]
# 3. Plot tracking_errors over time with matplotlib to see the transient vs. steady state.
