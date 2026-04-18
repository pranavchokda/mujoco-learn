# 03_control/02_pd_controller.py
#
# WHAT: Implement a PD (Proportional-Derivative) controller to hold a target angle.
# WHY:  PD control is the simplest "close the loop" controller. It's also the
#       foundation of most robot joint controllers in practice.
#       Formula:  u = -Kp * (q - q_target) - Kd * q_dot
# RUN:  python 03_control/02_pd_controller.py

import mujoco
import mujoco.viewer
import numpy as np

MODEL_PATH = "models/pendulum.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 1 — Define target and gains
# ---------------------------------------------------------------------------
# We want the pendulum to hold at q_target = 0.8 radians (roughly 46 degrees).
#
# Kp (proportional gain): how hard to push toward the target.
# Kd (derivative gain):   how hard to resist velocity (damping).
#
# TODO: Set reasonable starting values. Suggested: Kp=10.0, Kd=1.0
# Tune these later to see how they affect stability and overshoot.
q_target = 0.8
Kp = ...
Kd = ...

# ---------------------------------------------------------------------------
# STEP 2 — Set initial state far from target
# ---------------------------------------------------------------------------
# TODO: Set data.qpos[0] = 0.0 (vertical, far from target) and mj_forward
...

# ---------------------------------------------------------------------------
# STEP 3 — PD control loop
# ---------------------------------------------------------------------------
# At each step:
#   1. Compute the error:  e = q - q_target   (current angle minus desired)
#   2. Compute the torque: u = -Kp * e - Kd * q_dot
#   3. Clip u to ctrlrange, then write to data.ctrl[0]
#   4. Step the simulation
#
# TODO: Implement the loop for 5 seconds. Collect time, angle, and ctrl each step.
n_steps = int(5.0 / model.opt.timestep)
history = {"time": [], "angle": [], "ctrl": []}

for i in range(n_steps):
    q     = data.qpos[0]   # current angle
    q_dot = data.qvel[0]   # current angular velocity

    # TODO: compute PD torque
    u = ...

    # TODO: clip to actuator limits and apply
    lo, hi = model.actuator_ctrlrange[0]
    data.ctrl[0] = ...

    # TODO: record and step
    history["time"].append(data.time)
    history["angle"].append(q)
    history["ctrl"].append(data.ctrl[0])
    mujoco.mj_step(model, data)

# ---------------------------------------------------------------------------
# STEP 4 — Report steady-state error
# ---------------------------------------------------------------------------
# TODO: Print the mean error in the last 100 steps (steady state)
last_angles = history["angle"][-100:]
steady_state_error = ...
print(f"Target angle       : {q_target:.4f} rad")
print(f"Steady-state angle : {np.mean(last_angles):.4f} rad")
print(f"Steady-state error : {steady_state_error:.6f} rad")

# ---------------------------------------------------------------------------
# STEP 5 (optional) — Visualize in the viewer
# ---------------------------------------------------------------------------
# TODO (optional): Rerun the loop above but inside a viewer context.
# Draw a horizontal line or site at q_target for visual reference.
# Hint: reset data first, then use the same pattern as 02_visualization/01_passive_viewer.py

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Set Kp very high (e.g., 200) — notice oscillation. Now increase Kd to damp it.
# 2. Set Kd = 0 — what happens? (pure proportional control)
# 3. Change q_target to np.pi (upright position). Can PD balance it? Why not?
# 4. Try the same controller on arm2dof.xml with 2 joints — you'll need 2 PD loops.
