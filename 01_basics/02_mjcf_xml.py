# 01_basics/02_mjcf_xml.py
#
# WHAT: Understand MJCF (MuJoCo XML) by building a minimal model from a string.
# WHY:  Instead of always loading from a file, you can define models inline.
#       This makes it easy to experiment with geometry, joints, and actuators
#       without editing separate files.
# RUN:  python 01_basics/02_mjcf_xml.py

import mujoco

# ---------------------------------------------------------------------------
# STEP 1 — Define a model as an XML string
# ---------------------------------------------------------------------------
# The simplest possible model: a free-floating box with no joints or actuators.
# Study the structure — every MJCF file follows this hierarchy:
#   <mujoco>
#     <option .../>        ← simulation settings (timestep, gravity, ...)
#     <worldbody>          ← the scene; all bodies live here
#       <body ...>
#         <joint .../>     ← degrees of freedom
#         <geom  .../>     ← collision + visual shape
#       </body>
#     </worldbody>
#     <actuator> ... </actuator>
#   </mujoco>
#
# TODO: Fill in the XML string below. Add:
#   - <option timestep="0.01" gravity="0 0 -9.81"/>
#   - A <body> called "box" at position "0 0 1"
#   - Inside that body: a <joint type="free"/> (6-DOF free-floating)
#   - Inside that body: a <geom type="box" size="0.1 0.1 0.1"/>
XML = """
<mujoco model="minimal">
  <!-- TODO: add <option .../> -->
  <worldbody>
    <!-- TODO: add your body with a free joint and a box geom -->
  </worldbody>
</mujoco>
"""

# ---------------------------------------------------------------------------
# STEP 2 — Load from string and inspect
# ---------------------------------------------------------------------------
# TODO: Load the model from the XML string above
#       Use: mujoco.MjModel.from_xml_string(XML)
model = ...
data  = ...

# TODO: Print the following to understand model dimensions:
#   - model.nq   → number of position coordinates (7 for a free joint: 3 pos + 4 quat)
#   - model.nv   → number of velocity DOFs        (6 for a free joint)
#   - model.nbody → number of bodies (including the implicit worldbody)
...

# ---------------------------------------------------------------------------
# STEP 3 — Add a hinge joint and observe the difference
# ---------------------------------------------------------------------------
# TODO: Copy the XML above into XML2 and change the <joint type="free"/> to
#       <joint type="hinge" axis="0 1 0"/>
#       Load it, and print nq and nv again — notice they drop to 1 each.
XML2 = """..."""

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Add a second body as a child of the first — what happens to nbody?
# 2. Add rgba="1 0 0 1" to the geom — you'll see the color in the viewer later.
# 3. Open models/pendulum.xml and map each tag back to what you learned here.
