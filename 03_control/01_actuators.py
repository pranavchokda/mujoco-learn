# 03_control/01_actuators.py
#
# WHAT: Understand how to send control signals to actuators.
# WHY:  data.ctrl is the single array you write to in order to drive a robot.
#       Understanding how ctrl maps to forces/torques is the first step to
#       building any controller.
# RUN:  python 03_control/01_actuators.py

import mujoco
import numpy as np

MODEL_PATH = "models/pendulum.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 1 — Inspect actuator metadata
# ---------------------------------------------------------------------------
# model.nu is the number of actuators.
# model.actuator_ctrlrange gives the (lo, hi) limits for each actuator.
# model.actuator_gear gives the force scaling for each actuator.
#
# TODO: Print:
#   - model.nu
#   - model.actuator_ctrlrange   (shape: (nu, 2))
#   - model.actuator_gear        (shape: (nu, 6) — first column is the scalar gear)
print("=== Actuator metadata ===")
...

# ---------------------------------------------------------------------------
# STEP 2 — Apply a constant control and observe
# ---------------------------------------------------------------------------
# data.ctrl is a (nu,) array. Set it before calling mj_step.
# MuJoCo will clip values outside ctrlrange automatically.
#
# TODO:
#   1. Set data.ctrl[0] = 1.0   (max positive torque)
#   2. Run 200 steps and collect data.qpos[0] at each step
#   3. Print the final angle (data.qpos[0]) and velocity (data.qvel[0])
n_steps = 200
angles  = np.zeros(n_steps)

for i in range(n_steps):
    # TODO: set ctrl, step, record angle
    ...

print(f"\nFinal angle    : {data.qpos[0]:.4f} rad")
print(f"Final velocity : {data.qvel[0]:.4f} rad/s")

# ---------------------------------------------------------------------------
# STEP 3 — Clip behavior
# ---------------------------------------------------------------------------
# MuJoCo clips ctrl to ctrlrange before computing forces.
# Verify this by setting an out-of-range value and checking what force is applied.
#
# TODO:
#   1. Reset the simulation
#   2. Set data.ctrl[0] = 999.0  (way above ctrlrange)
#   3. Call mj_step once
#   4. Print data.actuator_force[0] — it should equal the gear * ctrlrange_max
mujoco.mj_resetData(model, data)
...
print(f"\nActuator force with ctrl=999 : {data.actuator_force[0]:.4f} N·m")
print(f"Expected (gear * ctrlrange_max): {model.actuator_gear[0, 0] * model.actuator_ctrlrange[0, 1]:.4f}")

# ---------------------------------------------------------------------------
# STEP 4 — Zero control (passive dynamics)
# ---------------------------------------------------------------------------
# TODO:
#   1. Reset the sim, set data.qpos[0] = 1.0 (tilted), mj_forward
#   2. Leave data.ctrl at zeros (default)
#   3. Run 500 steps, collect angle at each step
#   4. Print the min and max angle — the pendulum should swing freely
#      with damping eventually bringing it to rest
mujoco.mj_resetData(model, data)
...

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Switch to cartpole.xml (2 actuators). Set ctrl[0]=5 (force on cart) and
#    watch the pole response.
# 2. Try a sinusoidal control: data.ctrl[0] = np.sin(data.time * 2 * np.pi)
# 3. Change model.dof_damping[0] at runtime to reduce damping and see longer swings.
