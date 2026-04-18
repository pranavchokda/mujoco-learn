# 02_visualization/01_passive_viewer.py
#
# WHAT: Launch MuJoCo's built-in interactive viewer while running a simulation.
# WHY:  Seeing the physics in motion is the fastest way to debug models and
#       understand what your controller is doing. The passive viewer runs the
#       sim for you — all you do is supply the model and data.
# RUN:  python 02_visualization/01_passive_viewer.py
#
# CONTROLS (once the window opens):
#   Left-drag    → rotate camera
#   Right-drag   → pan camera
#   Scroll       → zoom
#   Space        → pause / resume
#   Backspace    → reset simulation
#   Ctrl+A       → toggle actuator controls panel (sliders)
#   F1           → help overlay

import mujoco
import mujoco.viewer

MODEL_PATH = "models/pendulum.xml"

# ---------------------------------------------------------------------------
# STEP 1 — Load model and set an interesting initial state
# ---------------------------------------------------------------------------
# TODO:
#   1. Load the model and create MjData as usual
#   2. Set data.qpos[0] = 1.0  (start the pendulum tilted ~57 degrees)
#   3. Call mj_forward to sync the derived state
model = ...
data  = ...
...

# ---------------------------------------------------------------------------
# STEP 2 — Launch the passive viewer
# ---------------------------------------------------------------------------
# mujoco.viewer.launch_passive returns a handle to the viewer window.
# It runs the rendering in a background thread — your loop controls the sim.
#
# The `with` block ensures the window is properly closed when the loop ends.
#
# TODO: Fill in the simulation loop inside the with block.
#   The loop should:
#   a. Check if the viewer is still running: viewer.is_running()
#   b. Advance the sim one step: mujoco.mj_step(model, data)
#   c. Sync the viewer to the new state: viewer.sync()
#
# This pattern — step → sync — is the standard render loop in MuJoCo.

with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        # TODO: step and sync
        ...

# ---------------------------------------------------------------------------
# STEP 3 — Control loop speed (optional but important)
# ---------------------------------------------------------------------------
# The loop above runs as fast as your CPU allows — much faster than real time.
# To run at real-time speed, sleep for (timestep) seconds after each step.
#
# TODO (optional): Import `time` and add:
#   time.sleep(model.opt.timestep)
# inside the loop. Compare the feel with and without the sleep.

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Swap pendulum.xml for cartpole.xml or arm2dof.xml.
# 2. Apply a constant torque: set data.ctrl[0] = 1.0 before mj_step.
#    Watch the pendulum accelerate.
# 3. Print data.time inside the loop every 100 steps — notice how fast it runs
#    without the sleep vs. with it.
