# GUIDE.py — Start here.
#
# This repo teaches MuJoCo through runnable Python files.
# Each file introduces one concept. Complete them in order.
# Every file has:
#   - A header explaining WHAT and WHY
#   - TODO comments marking exactly what to implement
#   - A "THINGS TO TRY" section for going deeper
#
# =============================================================================
# SETUP
# =============================================================================
#
#   python -m venv .venv
#   source .venv/bin/activate          # Windows: .venv\Scripts\activate
#
#   pip install -e ".[viz,rl,dev]"     # installs mujoco + numpy + gymnasium + ...
#
# All scripts must be run from the repo root so that paths like
# "models/pendulum.xml" resolve correctly:
#   python 01_basics/01_hello_mujoco.py
#
# =============================================================================
# CURRICULUM
# =============================================================================
#
# 01_basics/
#   01_hello_mujoco.py     Load a model, step once, read state.
#   02_mjcf_xml.py         Build models from XML strings. Understand the format.
#   03_model_vs_data.py    MjModel (static) vs MjData (dynamic). Named lookups.
#   04_simulation_loop.py  The sim loop. mj_step vs mj_forward. Reset.
#
# 02_visualization/
#   01_passive_viewer.py   Interactive viewer. The step→sync loop.
#   02_offscreen_render.py Headless rendering to NumPy arrays. Save images/video.
#
# 03_control/
#   01_actuators.py        data.ctrl. Clip behavior. Passive dynamics.
#   02_pd_controller.py    PD controller. Gains. Steady-state error.
#   03_trajectory.py       Trajectory generation. Tracking error.
#
# 04_sensing/
#   01_state_readout.py    qpos, qvel, xpos, site_xpos. Cartesian velocity.
#   02_sensors.py          Sensor definitions. data.sensordata. Obs vectors.
#   03_contacts.py         data.contact. mj_contactForce. Geom pairs.
#
# 05_gymnasium/
#   01_wrap_as_env.py      Gymnasium env wrapper. Obs/act spaces. step/reset.
#   02_random_policy.py    Evaluation loop. Random vs heuristic baseline.
#
# =============================================================================
# MODELS
# =============================================================================
#
# models/pendulum.xml    — 1-DOF pendulum. Used in basics, visualization, control.
# models/cartpole.xml    — Cart + pole. Classic control benchmark.
# models/arm2dof.xml     — 2-DOF planar arm with end-effector site.
#
# =============================================================================
# KEY CONCEPTS CHEATSHEET
# =============================================================================

# --- The two core objects ---
import mujoco
model = mujoco.MjModel.from_xml_path("models/pendulum.xml")  # static geometry/params
data  = mujoco.MjData(model)                                  # dynamic state

# --- Simulation functions ---
mujoco.mj_step(model, data)      # advance one timestep (collision + integration)
mujoco.mj_forward(model, data)   # recompute kinematics WITHOUT advancing time
mujoco.mj_resetData(model, data) # reset to initial state (time=0, qpos=defaults)

# --- State access ---
data.time        # float: current simulation time (seconds)
data.qpos        # (nq,) joint positions
data.qvel        # (nv,) joint velocities
data.ctrl        # (nu,) actuator control inputs  ← write here to drive the robot
data.sensordata  # (nsensordata,) flat sensor readings

# --- Cartesian state (available after mj_forward or mj_step) ---
data.xpos        # (nbody, 3)  body origin positions in world frame
data.xmat        # (nbody, 9)  body rotation matrices (row-major)
data.site_xpos   # (nsite, 3)  site positions in world frame

# --- Named lookups ---
model.body("link1").id           # body id by name
model.joint("joint1").qposadr    # index into qpos for this joint
mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "link1")  # alternative

# --- Rendering ---
renderer = mujoco.Renderer(model, height=480, width=640)
renderer.update_scene(data)
frame = renderer.render()        # (H, W, 3) uint8 RGB

# --- Interactive viewer ---
with mujoco.viewer.launch_passive(model, data) as viewer:
    while viewer.is_running():
        mujoco.mj_step(model, data)
        viewer.sync()
