# 05_gymnasium/02_random_policy.py
#
# WHAT: Run and evaluate a random policy in the PendulumEnv, then compare to
#       a hand-tuned policy. The baseline for any RL agent is "how bad is random?"
# WHY:  Before training a neural network policy, you need a baseline and a
#       proper evaluation loop. This also verifies your env is working correctly.
# RUN:  python 05_gymnasium/02_random_policy.py
#
# NOTE: Run 01_wrap_as_env.py first to make sure PendulumEnv works.

import numpy as np
from wrap_as_env import PendulumEnv   # import our env from the previous file

# ---------------------------------------------------------------------------
# STEP 1 — Evaluation helper
# ---------------------------------------------------------------------------
# TODO: Implement evaluate_policy(env, policy_fn, n_episodes=10).
#   - policy_fn(obs) → action
#   - Run n_episodes full episodes, collect total reward per episode
#   - Return: mean_reward, std_reward
#
def evaluate_policy(env, policy_fn, n_episodes=10, seed=0):
    episode_rewards = []
    for ep in range(n_episodes):
        obs, _ = env.reset(seed=seed + ep)
        total_reward = 0.0
        terminated = truncated = False
        while not (terminated or truncated):
            action = policy_fn(obs)
            obs, reward, terminated, truncated, _ = env.step(action)
            total_reward += reward
        episode_rewards.append(total_reward)
    return np.mean(episode_rewards), np.std(episode_rewards)

# ---------------------------------------------------------------------------
# STEP 2 — Random policy
# ---------------------------------------------------------------------------
# TODO: Define random_policy(obs) that ignores obs and returns a random
#       action sampled from the env's action_space.
# Hint: you'll need access to the env's action_space inside the function,
#       or just sample np.random.uniform(-2, 2, size=(1,)).astype(np.float32)
def random_policy(obs):
    ...

# ---------------------------------------------------------------------------
# STEP 3 — Simple heuristic policy (hand-tuned)
# ---------------------------------------------------------------------------
# A PD-like policy using the observation directly.
# obs = [cos(angle), sin(angle), ang_vel]
# Recover angle from obs: angle = atan2(sin, cos) = atan2(obs[1], obs[0])
# Then apply: action = -Kp * angle - Kd * ang_vel
#
# TODO: Implement heuristic_policy(obs) with Kp=2.0, Kd=0.5
def heuristic_policy(obs):
    cos_a, sin_a, ang_vel = obs
    # TODO: recover angle and compute PD torque
    angle = ...
    torque = ...
    return np.array([np.clip(torque, -2.0, 2.0)], dtype=np.float32)

# ---------------------------------------------------------------------------
# STEP 4 — Compare policies
# ---------------------------------------------------------------------------
# TODO:
#   1. Create the env
#   2. Evaluate both policies with n_episodes=20
#   3. Print results in a readable table
if __name__ == "__main__":
    env = PendulumEnv()

    # TODO: evaluate and print results for both policies
    ...

    env.close()

# ---------------------------------------------------------------------------
# EXPECTED OUTPUT (approximately)
# ---------------------------------------------------------------------------
# Policy            | Mean Reward | Std
# ------------------|-------------|-------
# Random            |  ~-1200     | ~200
# Heuristic (PD)    |  ~-200      | ~80
#
# The gap between random and heuristic is your "RL headroom" — the room for
# a trained agent to improve.

# ---------------------------------------------------------------------------
# THINGS TO TRY
# ---------------------------------------------------------------------------
# 1. Tune Kp and Kd in heuristic_policy to minimize the mean reward magnitude.
# 2. Render a few episodes to video using render_mode="rgb_array".
# 3. Install stable-baselines3 and train a real agent:
#    from stable_baselines3 import SAC
#    model = SAC("MlpPolicy", env, verbose=1)
#    model.learn(total_timesteps=50_000)
#    Then evaluate with model.predict(obs) as the policy_fn.
