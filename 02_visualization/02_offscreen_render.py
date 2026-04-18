# 02_visualization/02_offscreen_render.py
#
# WHAT: Render simulation frames to NumPy arrays without opening a window.
# WHY:  Offscreen rendering is essential for headless servers, saving videos,
#       generating training data for vision-based RL, and debugging on remote
#       machines (SSH, Docker, CI).
# RUN:  python 02_visualization/02_offscreen_render.py
#
# OUTPUT: saves "frames/frame_000.png" ... "frames/frame_099.png"
#         and "pendulum.mp4" if imageio is installed.

import mujoco
import numpy as np
import os

MODEL_PATH = "models/pendulum.xml"

model = mujoco.MjModel.from_xml_path(MODEL_PATH)
data  = mujoco.MjData(model)

# ---------------------------------------------------------------------------
# STEP 1 — Create an offscreen renderer
# ---------------------------------------------------------------------------
# MjRenderer allocates an OpenGL context and a framebuffer.
# width and height are in pixels.
#
# TODO: Create a renderer with width=640, height=480
#       Use: mujoco.Renderer(model, height=480, width=640)
renderer = ...

# ---------------------------------------------------------------------------
# STEP 2 — Set initial state and render one frame
# ---------------------------------------------------------------------------
# To render, you must:
#   1. Update the scene from current data: renderer.update_scene(data)
#   2. Render to a NumPy array:           renderer.render()
#      Returns an (H, W, 3) uint8 RGB array.
#
# TODO:
#   1. Set data.qpos[0] = 1.2 and call mj_forward
#   2. Call renderer.update_scene(data)
#   3. Call renderer.render() and store the result as `frame`
#   4. Print frame.shape and frame.dtype
data.qpos[0] = 1.2
mujoco.mj_forward(model, data)
...
print("Frame shape:", ...)
print("Frame dtype:", ...)

# ---------------------------------------------------------------------------
# STEP 3 — Render a sequence of frames
# ---------------------------------------------------------------------------
# TODO:
#   1. Reset data with mujoco.mj_resetData(model, data)
#   2. Set data.qpos[0] = 1.2 and mj_forward again
#   3. Create the output directory: os.makedirs("frames", exist_ok=True)
#   4. Loop 100 steps:
#      a. mj_step
#      b. renderer.update_scene(data)
#      c. frame = renderer.render()
#      d. Save the frame every 10 steps using the helper below
#
# Hint: use `import mediapy` or PIL to save. A minimal PIL save:
#   from PIL import Image
#   Image.fromarray(frame).save(f"frames/frame_{i:03d}.png")

os.makedirs("frames", exist_ok=True)
...

# ---------------------------------------------------------------------------
# STEP 4 (optional) — Change the camera angle
# ---------------------------------------------------------------------------
# renderer.update_scene accepts an optional `camera` argument.
# You can pass a camera name (string) defined in the XML, or configure a
# free camera with mujoco.MjvCamera().
#
# TODO (optional):
#   cam = mujoco.MjvCamera()
#   cam.azimuth   = 90    # horizontal rotation degrees
#   cam.elevation = -20   # tilt down in degrees
#   cam.distance  = 2.5   # distance from the lookat point
#   renderer.update_scene(data, camera=cam)

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Try rendering with different resolutions (128x128 for RL, 1920x1080 for video).
# 2. Render depth instead of RGB:
#    renderer.enable_depth_rendering()
#    depth = renderer.render()    # (H, W) float32 array of distances
# 3. Use `mediapy.write_video("pendulum.mp4", frames, fps=50)` to create a video.
