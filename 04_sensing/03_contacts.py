# 04_sensing/03_contacts.py
#
# WHAT: Detect collisions and read contact forces from the simulation.
# WHY:  Contact detection is critical for manipulation, locomotion, and safety.
#       Understanding how MuJoCo reports contacts lets you build touch-aware
#       controllers and shaped reward functions.
# RUN:  python 04_sensing/03_contacts.py

import mujoco
import numpy as np

# ---------------------------------------------------------------------------
# STEP 1 — Build a model with a falling box that hits the floor
# ---------------------------------------------------------------------------
# We'll use a simple inline XML: a box with a free joint dropped onto a plane.
#
# TODO: Fill in the XML below.
#   - Add a ground plane:  <geom name="floor" type="plane" size="5 5 0.1"/>
#   - Add a box body at height z=0.5 with a free joint and a box geom:
#     <body name="box" pos="0 0 0.5">
#       <joint type="free"/>
#       <geom name="box" type="box" size="0.1 0.1 0.1" mass="1"/>
#     </body>
XML = """
<mujoco model="contact_demo">
  <option timestep="0.005" gravity="0 0 -9.81"/>
  <worldbody>
    <!-- TODO: floor geom -->
    <!-- TODO: box body -->
  </worldbody>
</mujoco>
"""

model = mujoco.MjModel.from_xml_string(XML)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 2 — Drop the box and detect first contact
# ---------------------------------------------------------------------------
# data.ncon    → number of active contacts this step
# data.contact → array of mjContact structs (length data.ncon)
# Each contact has:
#   .pos     (3,) world-frame contact point
#   .frame   (9,) contact frame (normal is frame[0:3])
#   .geom1, .geom2  → indices of the two colliding geoms
#   .dist    → penetration depth (negative = penetrating)
#
# TODO:
#   1. Run the simulation until data.ncon > 0 (box hits the floor)
#   2. Print the step number and data.time when contact first appears
#   3. Print data.ncon and the contact point position (data.contact[0].pos)
#   4. Print the contact normal: data.contact[0].frame[:3]
print("=== Waiting for contact ===")
for step in range(10000):
    mujoco.mj_step(model, data)
    if data.ncon > 0:
        # TODO: print contact info
        break

# ---------------------------------------------------------------------------
# STEP 3 — Read contact forces
# ---------------------------------------------------------------------------
# Contact forces are not stored directly in data.contact.
# Use mj_contactForce to extract the 6D wrench at a contact:
#   force = np.zeros(6)
#   mujoco.mj_contactForce(model, data, contact_id, force)
#   force[:3] → force in contact frame  (normal force is force[0])
#   force[3:] → torque in contact frame
#
# TODO:
#   1. Run 10 more steps so the box is resting
#   2. Loop over range(data.ncon) and for each contact:
#      a. Call mj_contactForce to get the wrench
#      b. Print the normal force magnitude (force[0])
for _ in range(10):
    mujoco.mj_step(model, data)

print("\n=== Contact forces (resting) ===")
for i in range(data.ncon):
    force = np.zeros(6)
    # TODO: call mj_contactForce and print normal force
    ...

# ---------------------------------------------------------------------------
# STEP 4 — Identify which geoms are in contact
# ---------------------------------------------------------------------------
# data.contact[i].geom1 and .geom2 are geom indices.
# Use model.geom(idx).name to get the name.
#
# TODO: For each contact, print the names of the two colliding geoms.
print("\n=== Contacting geom pairs ===")
for i in range(data.ncon):
    g1 = data.contact[i].geom1
    g2 = data.contact[i].geom2
    # TODO: print geom names
    ...

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Add a second box and drop them together — how many contacts form?
# 2. Add a <touch name="floor_touch" site="..."/> sensor over the floor geom
#    and compare its reading to mj_contactForce output.
# 3. Change the box geom to a sphere — does the number of contacts change?
