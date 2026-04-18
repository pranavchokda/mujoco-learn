# 04_sensing/02_sensors.py
#
# WHAT: Define sensors in MJCF and read them via data.sensordata.
# WHY:  Sensors decouple "what you observe" from "what MuJoCo computes internally".
#       In RL, your observation vector is almost always built from sensor readings.
# RUN:  python 04_sensing/02_sensors.py

import mujoco
import numpy as np

# ---------------------------------------------------------------------------
# STEP 1 — A model with explicit sensors
# ---------------------------------------------------------------------------
# The arm2dof.xml already defines: j1_pos, j2_pos, j1_vel, j2_vel, ee_pos.
# We'll load it and explore data.sensordata.
#
# TODO: Load models/arm2dof.xml
MODEL_PATH = "models/arm2dof.xml"
model = ...
data  = ...

# ---------------------------------------------------------------------------
# STEP 2 — Inspect sensor metadata
# ---------------------------------------------------------------------------
# model.nsensor  → number of sensors
# model.sensor_adr[i]    → starting index in data.sensordata for sensor i
# model.sensor_dim[i]    → how many floats sensor i produces
# model.sensor(i).name   → sensor name
#
# TODO: Loop over all sensors and print: index, name, adr, dim
print("=== Sensor metadata ===")
for i in range(model.nsensor):
    # TODO: print sensor i's name, address, and dimension
    ...

# ---------------------------------------------------------------------------
# STEP 3 — Read sensordata
# ---------------------------------------------------------------------------
# data.sensordata is a flat (sum of all sensor dims,) float64 array.
# Each sensor's readings start at model.sensor_adr[i].
#
# TODO:
#   1. Set data.qpos[:] = [0.4, -0.6] and call mj_forward
#   2. For each sensor, slice sensordata[adr : adr+dim] and print the values
data.qpos[:] = [0.4, -0.6]
mujoco.mj_forward(model, data)
print("\n=== Sensor readings at qpos=[0.4, -0.6] ===")
for i in range(model.nsensor):
    # TODO: slice and print
    ...

# ---------------------------------------------------------------------------
# STEP 4 — Build an observation vector (RL-style)
# ---------------------------------------------------------------------------
# In RL, you typically concatenate all sensor readings into one flat array.
# This is your "observation" that the policy receives.
#
# TODO: Construct `obs` by concatenating all sensor readings in order.
#       Use np.concatenate([...]) or just copy data.sensordata.
obs = ...
print(f"\nObservation vector (length {len(obs)}): {obs}")

# ---------------------------------------------------------------------------
# STEP 5 — Add a custom sensor via XML string
# ---------------------------------------------------------------------------
# Let's add an accelerometer at the end-effector site.
# Accelerometers output (3,) — they measure proper acceleration in the site frame.
#
# TODO: Copy the arm2dof XML into a string, add this inside <sensor>:
#   <accelerometer name="ee_accel" site="ee"/>
# Then load it, set qpos/qvel, call mj_step, and print the accelerometer reading.
XML_WITH_ACCEL = """
<!-- TODO: paste arm2dof XML here, add accelerometer sensor -->
"""

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Add a <gyro name="ee_gyro" site="ee"/> sensor to measure angular velocity at the tip.
# 2. Add a <touch name="base_touch" site="..."/> sensor — it reads contact normal force.
# 3. Build a helper function: get_obs(model, data) → np.ndarray
#    that returns data.sensordata.copy() — you'll use this in every RL env.
