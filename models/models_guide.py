# models/models_guide.py
#
# WHAT: Visual guide to every model in this directory.
#       ASCII diagrams + live parameter inspection from the loaded model.
# RUN:  python models/models_guide.py   (from repo root)

import mujoco
import numpy as np

DIVIDER = "=" * 60

# ===========================================================================
#  MJCF XML — CORE CONCEPTS
# ===========================================================================
#
#  Every MJCF file is a tree of nested tags. Here is the mental model:
#
#  <mujoco>                 ← root, one per file
#  │
#  ├── <option/>            ← global simulation settings
#  │     timestep           how many seconds each mj_step advances
#  │     gravity            3D gravity vector (default: 0 0 -9.81)
#  │
#  ├── <worldbody>          ← the scene root (always fixed / inertial frame)
#  │   └── <body>           ← a rigid body; can be nested (parent → child)
#  │         pos="x y z"   position of this body's origin in PARENT frame
#  │         name="..."     human-readable identifier
#  │         │
#  │         ├── <joint/>   ← a degree of freedom between this body and parent
#  │         │     type     hinge | slide | ball | free
#  │         │     axis     rotation/slide axis in parent frame
#  │         │     range    joint limits [lo, hi] in radians or meters
#  │         │     damping  viscous damping (resists velocity)
#  │         │
#  │         └── <geom/>    ← collision shape + visual appearance
#  │               type     box | sphere | capsule | cylinder | plane | mesh
#  │               size     depends on type (see below)
#  │               pos      offset from body origin (default: 0 0 0)
#  │               rgba     color: red green blue alpha  (each 0–1)
#  │               mass     overrides density-based mass (optional)
#  │               fromto   for capsule: start and end points in body frame
#  │
#  ├── <actuator>           ← how you apply forces/torques
#  │   └── <motor/>         simplest actuator: maps ctrl[i] → force/torque
#  │         joint          which joint this motor drives
#  │         gear           force scaling factor (ctrl × gear = applied force)
#  │         ctrlrange      valid range for data.ctrl[i]; clipped outside
#  │
#  └── <sensor>             ← what you can read from data.sensordata
#      └── (various)        jointpos, jointvel, framepos, accelerometer, …
#
#  GEOM SIZE cheatsheet:
#    box        size="hx hy hz"         half-extents on each axis
#    sphere     size="r"                radius
#    capsule    fromto + size="r"       radius; length from fromto
#    cylinder   size="r h"              radius, half-height
#    plane      size="hx hy thickness"  extends ±hx, ±hy; thickness is visual


# ===========================================================================
#  1.  PENDULUM
# ===========================================================================
print(DIVIDER)
print("PENDULUM  (models/pendulum.xml)")
print(DIVIDER)
print("""
PHYSICAL DIAGRAM
                     ─── worldbody origin (0,0,0)
                         │
                    ┌────┴────┐   body: "pivot"  pos="0 0 1"
                    │  pivot  │   joint: "hinge"  axis="0 1 0"  (rotates in XZ plane)
                    └────┬────┘
                         │  geom: "rod"  capsule  fromto="0 0 0 → 0 0 -1"
                         │              size=0.02 (radius)
                         │
                         ●   body: "bob"  pos="0 0 -1"
                             geom: sphere  size=0.05
                             site: none

COORDINATE FRAME
    Z ↑
    │    Y (into screen)
    │  ╱
    │╱____  X →

    The hinge rotates around Y → pendulum swings in the XZ plane.
    q=0   → rod points straight DOWN  (stable equilibrium)
    q=π   → rod points straight UP    (unstable — try to balance here!)

JOINT: hinge
    axis="0 1 0"     rotates around Y
    damping=0.1      light viscous friction
    qpos[0]          angle in radians
    qvel[0]          angular velocity in rad/s

ACTUATOR: motor "torque"
    gear=1           ctrl[0] directly equals torque in N·m
    ctrlrange="-2 2" maximum ±2 N·m
""")

model = mujoco.MjModel.from_xml_path("models/pendulum.xml")
data  = mujoco.MjData(model)
print(f"  nq={model.nq}  nv={model.nv}  nu={model.nu}  nbody={model.nbody}  ngeom={model.ngeom}")
print(f"  timestep    : {model.opt.timestep} s")
print(f"  gravity     : {model.opt.gravity}")
print(f"  ctrlrange   : {model.actuator_ctrlrange}")
print(f"  dof_damping : {model.dof_damping}")


# ===========================================================================
#  2.  CARTPOLE
# ===========================================================================
print()
print(DIVIDER)
print("CARTPOLE  (models/cartpole.xml)")
print(DIVIDER)
print("""
PHYSICAL DIAGRAM

                         ●  body: "tip"  (visual only)
                         │
                         │  geom: "pole"  capsule  fromto="0 0 0 → 0 0 0.6"
                         │
                    ┌────┴────┐  body: "pole"  pos="0 0 0.05"
                    │  cart   │  joint: "hinge"  axis="0 1 0"  ← pole rotates around Y
                    └────┬────┘
                         │
    ════════════════════════════════  geom: "rail"  box  (static, in worldbody)
                         ↕
               joint: "slider"  axis="1 0 0"  ← cart slides along X

JOINTS (2 DOF)
    slider  type=slide  axis="1 0 0"   qpos[0] = cart X position (m)
    hinge   type=hinge  axis="0 1 0"   qpos[1] = pole angle (rad, 0 = upright)

    Note: q=0 for the hinge means the pole points UP (because the pole body
    is attached at the top of the cart and geom goes upward from there).

ACTUATOR (1)
    motor "force"  drives the slider joint
    ctrlrange="-10 10"   force in Newtons along X
    The pole is NOT actuated — it's passively balanced by the cart.

SENSORS (4)
    cart_pos   → data.sensordata[0]    cart X position
    cart_vel   → data.sensordata[1]    cart X velocity
    pole_angle → data.sensordata[2]    pole angle (rad)
    pole_vel   → data.sensordata[3]    pole angular velocity
""")

model = mujoco.MjModel.from_xml_path("models/cartpole.xml")
data  = mujoco.MjData(model)
print(f"  nq={model.nq}  nv={model.nv}  nu={model.nu}  nbody={model.nbody}  ngeom={model.ngeom}")
print(f"  timestep    : {model.opt.timestep} s")
print(f"  gravity     : {model.opt.gravity}")
print(f"  ctrlrange   : {model.actuator_ctrlrange}")

# Show sensor layout
print(f"\n  Sensor layout (adr = index into data.sensordata):")
for i in range(model.nsensor):
    adr = model.sensor_adr[i]
    dim = model.sensor_dim[i]
    print(f"    [{adr}:{adr+dim}]  {model.sensor(i).name}")


# ===========================================================================
#  3.  ARM 2-DOF
# ===========================================================================
print()
print(DIVIDER)
print("ARM 2-DOF  (models/arm2dof.xml)")
print(DIVIDER)
print("""
PHYSICAL DIAGRAM (top-down view, gravity OFF — purely planar)

         Y
         ↑
         │               ★ site: "target"  pos="0.5 0.3 0"
         │                  (green sphere — where you want the ee to go)
         │
         │           ●  site: "ee"  (red sphere — end-effector)
         │          /
         │    link2 /  0.3 m   body: "link2"  joint: "joint2" (hinge, Z axis)
         │        ●
         │       /
         │ link1/  0.4 m       body: "link1"  joint: "joint1" (hinge, Z axis)
         │     /
    ─────●─────────────→ X
         body: "base"  (fixed cylinder)

JOINTS (2 DOF — both revolute around Z)
    joint1  axis="0 0 1"   qpos[0] = shoulder angle (rad)  range=[-π, π]
    joint2  axis="0 0 1"   qpos[1] = elbow angle    (rad)  range=[-π, π]

    Both rotate in the XY plane (Z is up, gravity=0).

FORWARD KINEMATICS (what mj_forward computes for you)
    With L1=0.4, L2=0.3, q1=qpos[0], q2=qpos[1]:
      ee_x = L1·cos(q1) + L2·cos(q1+q2)
      ee_y = L1·sin(q1) + L2·sin(q1+q2)
    → available in data.site_xpos[ee_id]

ACTUATORS (2)
    motor1  drives joint1   ctrlrange="-5  5"   N·m
    motor2  drives joint2   ctrlrange="-3  3"   N·m
    Gear=1 for both → ctrl[i] directly equals torque.

SITES
    "ee"      — end-effector tip (where the arm reaches)
    "target"  — static goal marker (doesn't move unless you change it)

SENSORS (5)
    j1_pos   joint1 angle
    j2_pos   joint2 angle
    j1_vel   joint1 velocity
    j2_vel   joint2 velocity
    ee_pos   end-effector XYZ position (3 values)
""")

model = mujoco.MjModel.from_xml_path("models/arm2dof.xml")
data  = mujoco.MjData(model)
print(f"  nq={model.nq}  nv={model.nv}  nu={model.nu}  nbody={model.nbody}  ngeom={model.ngeom}  nsite={model.nsite}")
print(f"  timestep    : {model.opt.timestep} s")
print(f"  gravity     : {model.opt.gravity}")
print(f"  ctrlrange   :\n    motor1: {model.actuator_ctrlrange[0]}\n    motor2: {model.actuator_ctrlrange[1]}")
print(f"  dof_damping : {model.dof_damping}")

# Show sensor layout
print(f"\n  Sensor layout:")
for i in range(model.nsensor):
    adr = model.sensor_adr[i]
    dim = model.sensor_dim[i]
    print(f"    [{adr}:{adr+dim}]  {model.sensor(i).name}  (dim={dim})")

# Show site positions at zero config
data.qpos[:] = 0
mujoco.mj_forward(model, data)
print(f"\n  Site positions at qpos=[0, 0] (arm fully extended along X):")
for i in range(model.nsite):
    print(f"    {model.site(i).name:10s}  {data.site_xpos[i]}")


# ===========================================================================
#  JOINT TYPE REFERENCE
# ===========================================================================
print()
print(DIVIDER)
print("JOINT TYPE REFERENCE")
print(DIVIDER)
print("""
  type="hinge"   1 DOF — rotation around a single axis
                 qpos stores the angle in radians
                 axis="0 1 0" → rotates around Y axis
                 Example: pendulum shoulder, door hinge

  type="slide"   1 DOF — translation along a single axis
                 qpos stores position in meters
                 axis="1 0 0" → slides along X
                 Example: piston, cart on a rail

  type="ball"    3 DOF — rotation in any direction (like a ball-and-socket)
                 qpos stores a quaternion [w, x, y, z]  → 4 values, nv += 3
                 Example: shoulder joint, camera gimbal

  type="free"    6 DOF — fully free-floating body (3 pos + 3 rot)
                 qpos = [x, y, z, qw, qx, qy, qz]  → 7 values, nv += 6
                 Example: thrown objects, floating robots
""")
