# 01_basics/01_hello_mujoco.py
#
# WHAT: Load a MuJoCo model and run a single simulation step.
# WHY:  Every MuJoCo program is built on three objects — MjModel, MjData, and
#       a handful of mj_* functions. Get comfortable with these first.
# RUN:  python 01_basics/01_hello_mujoco.py

import mujoco

# ---------------------------------------------------------------------------
# STEP 1 — Load the model
# ---------------------------------------------------------------------------
# MjModel is built once from an XML file. It is read-only during simulation:
# masses, geometries, joint limits, actuator specs, etc. live here.
#
# TODO: Load the pendulum model from "../models/pendulum.xml"
#       Use: mujoco.MjModel.from_xml_path(...) 

# ---------------------------------------------------------------------------
# STEP 2 — Create simulation data
# ---------------------------------------------------------------------------
# MjData is the mutable counterpart to MjModel. Every quantity that changes
# during simulation (joint positions, velocities, forces, sensor readings)
# lives here. Create one MjData per simulation instance.
#
# TODO: Create an MjData object from your model
#       Use: mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 3 — Step the simulation
# ---------------------------------------------------------------------------
# mj_step advances the simulation by exactly model.opt.timestep seconds.
# It runs: collision detection → constraint solving → numerical integration.
#
# TODO: Call mujoco.mj_step(model, data) once



# ---------------------------------------------------------------------------
# STEP 4 — Read the state
# ---------------------------------------------------------------------------
# After stepping, data holds the new state. Print the key fields below.
#
# TODO: Print the following fields and give each a label so you can read them:
#   - data.time       → simulation time in seconds
#   - data.qpos       → joint positions  (shape: model.nq)
#   - data.qvel       → joint velocities (shape: model.nv)
#
# Expected output (approximately, since the pendulum barely moved in 1 step):
#   time : 0.0100 s
#   qpos : [0.]
#   qvel : [0.]


# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Replace pendulum.xml with cartpole.xml — notice qpos/qvel have more elements.
# 2. Call mj_step 100 times in a loop and print data.time each iteration.
# 3. Print model.nq and model.nv — what do they represent?
