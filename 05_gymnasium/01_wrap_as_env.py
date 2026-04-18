# 05_gymnasium/01_wrap_as_env.py
#
# WHAT: Wrap a MuJoCo simulation as a Gymnasium-compatible environment.
# WHY:  Gymnasium (formerly OpenAI Gym) is the standard interface for RL
#       training libraries (Stable-Baselines3, CleanRL, etc.). Once you wrap
#       your sim as an env, you get training for free.
# RUN:  python 05_gymnasium/01_wrap_as_env.py
#
# INSTALL: pip install gymnasium

import mujoco
import numpy as np
import gymnasium as gym
from gymnasium import spaces

MODEL_PATH = "models/pendulum.xml"

# ---------------------------------------------------------------------------
# The Gymnasium contract
# ---------------------------------------------------------------------------
# Every env must implement:
#   reset(seed, options) → (obs, info)
#   step(action)         → (obs, reward, terminated, truncated, info)
#   observation_space    → spaces.Box describing obs shape/bounds
#   action_space         → spaces.Box describing action shape/bounds
#   close()              → clean up resources

class PendulumEnv(gym.Env):
    """
    Single pendulum: swing up and hold at the upright position (q=0).

    Observation (3,):  [cos(angle), sin(angle), angular_velocity]
    Action      (1,):  torque in [-2, 2] N·m
    Reward:            negative distance from upright + penalty for large torques
    Episode length:    200 steps (2 seconds at dt=0.01)
    """

    metadata = {"render_modes": ["human", "rgb_array"], "render_fps": 50}

    def __init__(self, render_mode=None):
        super().__init__()

        # Load model
        self.model = mujoco.MjModel.from_xml_path(MODEL_PATH)
        self.data  = mujoco.MjData(self.model)

        self.render_mode = render_mode
        self._renderer   = None
        self._viewer     = None
        self.max_steps   = 200
        self._step_count = 0

        # ----------------------------------------------------------------
        # STEP 1 — Define observation_space
        # ----------------------------------------------------------------
        # Our obs is [cos(q), sin(q), q_dot] — all bounded:
        #   cos/sin ∈ [-1, 1], q_dot ∈ [-8, 8] (practical limit)
        #
        # TODO: Define self.observation_space using spaces.Box.
        #   shape=(3,), dtype=np.float32
        #   low  = np.array([-1., -1., -8.], dtype=np.float32)
        #   high = np.array([ 1.,  1.,  8.], dtype=np.float32)
        self.observation_space = ...

        # ----------------------------------------------------------------
        # STEP 2 — Define action_space
        # ----------------------------------------------------------------
        # Single torque actuator, range [-2, 2] (from the XML ctrlrange).
        #
        # TODO: Define self.action_space using spaces.Box.
        #   shape=(1,), dtype=np.float32
        #   low=-2., high=2.
        self.action_space = ...

    # ----------------------------------------------------------------
    # STEP 3 — _get_obs helper
    # ----------------------------------------------------------------
    # TODO: Implement _get_obs(). It should return a (3,) float32 array:
    #   [cos(data.qpos[0]), sin(data.qpos[0]), data.qvel[0]]
    def _get_obs(self):
        ...

    # ----------------------------------------------------------------
    # STEP 4 — reset()
    # ----------------------------------------------------------------
    # TODO: Implement reset(). It should:
    #   1. Accept seed and call super().reset(seed=seed) to seed the RNG
    #   2. Call mujoco.mj_resetData(self.model, self.data)
    #   3. Randomize the initial angle: uniform in [-π, π]
    #      Use self.np_random.uniform(-np.pi, np.pi)
    #   4. Set data.qpos[0] to the random angle, call mj_forward
    #   5. Reset self._step_count = 0
    #   6. Return (_get_obs(), {})
    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        ...

    # ----------------------------------------------------------------
    # STEP 5 — step()
    # ----------------------------------------------------------------
    # TODO: Implement step(action). It should:
    #   1. Clip action to action_space bounds
    #   2. Set data.ctrl[0] = action[0]
    #   3. Call mujoco.mj_step(self.model, self.data)
    #   4. Increment self._step_count
    #   5. Compute reward (see formula below)
    #   6. Set truncated = (self._step_count >= self.max_steps)
    #   7. terminated = False  (no natural terminal state for swing-up)
    #   8. Return (obs, reward, terminated, truncated, {})
    #
    # Reward formula (classic pendulum):
    #   angle_cost  = angle² (angle = data.qpos[0], normalized to [-π, π])
    #   vel_cost    = 0.1 * angular_velocity²
    #   ctrl_cost   = 0.001 * action²
    #   reward      = -(angle_cost + vel_cost + ctrl_cost)
    # Higher reward = closer to upright with less effort.
    def step(self, action):
        ...

    # ----------------------------------------------------------------
    # STEP 6 — render()
    # ----------------------------------------------------------------
    # TODO: Implement render(). For render_mode="rgb_array":
    #   - Create self._renderer = mujoco.Renderer(self.model) if not exists
    #   - Call self._renderer.update_scene(self.data)
    #   - Return self._renderer.render()
    # For render_mode="human":
    #   - Use mujoco.viewer.launch_passive (same pattern as 02_visualization)
    def render(self):
        ...

    # ----------------------------------------------------------------
    # close()
    # ----------------------------------------------------------------
    def close(self):
        if self._renderer is not None:
            self._renderer.close()
        if self._viewer is not None:
            self._viewer.close()


# ---------------------------------------------------------------------------
# STEP 7 — Smoke test
# ---------------------------------------------------------------------------
# Run the env for one episode with random actions and verify shapes.
#
# TODO: Run the block below and confirm it prints without errors.
if __name__ == "__main__":
    env = PendulumEnv()

    # Check spaces
    print("obs space :", env.observation_space)
    print("act space :", env.action_space)

    obs, info = env.reset(seed=42)
    print(f"Initial obs shape: {obs.shape}, dtype: {obs.dtype}")

    total_reward = 0.0
    for step in range(200):
        action = env.action_space.sample()   # random policy
        obs, reward, terminated, truncated, info = env.step(action)
        total_reward += reward
        if terminated or truncated:
            break

    print(f"Episode done | steps: {step+1} | total reward: {total_reward:.2f}")
    env.close()
