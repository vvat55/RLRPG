"""Pętle treningowe i ewaluacyjne dla agentów bazowych oraz Q-Learning"""

import random
from typing import Dict, List, Optional, Tuple
import numpy as np

from src.agents import BaselineAgent, QLearningAgent
from src.environment import RPGGridEnv

from . import config as exp_cfg
from .metrics import count_collected_items, get_item_flag_indices


def run_q_learning_training(
    spec: exp_cfg.QExperimentSpec,
    seed: int,
    episodes: Optional[int] = None,
) -> Tuple[QLearningAgent, Dict[str, List[float]]]:
    """Pojedynczy trening Q-Learning"""
    if episodes is None:
        episodes = exp_cfg.EPISODES

    random.seed(seed)
    np.random.seed(seed)

    env = RPGGridEnv()
    env.REWARD_ITEM = spec.item_reward
    item_indices = get_item_flag_indices(env)

    agent = QLearningAgent(
        num_actions=env.num_actions,
        alpha=exp_cfg.ALPHA,
        gamma=spec.gamma,
        eps_start=exp_cfg.EPS_START,
        eps_end=exp_cfg.EPS_END,
        eps_decay=exp_cfg.EPS_DECAY,
    )

    history: Dict[str, List[float]] = {
        "rewards": [],
        "wins": [],
        "steps": [],
        "items": [],
        "q_size": [],
    }

    for _ in range(episodes):
        env.reset()
        state = env.get_state_tuple()
        total_reward = 0.0

        while not env.done:
            mask = env.get_action_mask() if spec.use_action_mask else None
            action = agent.select_action(state, action_mask=mask, training=True)

            _, reward, terminated, _, info = env.step(action)
            next_state = env.get_state_tuple()

            agent.update(state, action, reward, next_state, terminated)
            state = next_state
            total_reward += reward

        agent.decay_epsilon()

        history["rewards"].append(total_reward)
        history["wins"].append(1.0 if info["result"] == "win" else 0.0)
        history["steps"].append(float(env.steps))
        history["items"].append(float(count_collected_items(env, item_indices)))
        history["q_size"].append(float(len(agent.q_table)))

    return agent, history


def evaluate_q_agent(
    agent: QLearningAgent,
    spec: exp_cfg.QExperimentSpec,
    seed: int,
    eval_episodes: Optional[int] = None,
) -> Dict[str, float]:
    """Ewaluacja agenta Q-Learning zachłanego (epsilon = 0)"""
    if eval_episodes is None:
        eval_episodes = exp_cfg.Q_EVAL_EPISODES

    random.seed(seed)
    np.random.seed(seed)

    env = RPGGridEnv()
    env.REWARD_ITEM = spec.item_reward
    item_indices = get_item_flag_indices(env)

    rewards, wins, steps_list, items_list = [], [], [], []
    for _ in range(eval_episodes):
        env.reset()
        state = env.get_state_tuple()
        total_reward = 0.0

        while not env.done:
            mask = env.get_action_mask() if spec.use_action_mask else None
            action = agent.select_action(state, action_mask=mask, training=False)
            _, reward, _, _, info = env.step(action)
            state = env.get_state_tuple()
            total_reward += reward

        rewards.append(total_reward)
        wins.append(100.0 if info["result"] == "win" else 0.0)
        steps_list.append(float(env.steps))
        items_list.append(float(count_collected_items(env, item_indices)))

    return {
        "mean_reward": float(np.mean(rewards)),
        "win_rate": float(np.mean(wins)),
        "mean_steps": float(np.mean(steps_list)),
        "mean_items": float(np.mean(items_list)),
        "total_items": float(len(item_indices)),
    }


def evaluate_baseline(
    agent: BaselineAgent,
    eval_episodes: Optional[int] = None,
    seed: Optional[int] = None,
) -> Dict[str, float]:
    """Ewaluacja agenta bazowego"""
    if eval_episodes is None:
        eval_episodes = exp_cfg.BASELINE_EVAL_EPISODES
    if seed is None:
        seed = exp_cfg.BASELINE_SEED

    random.seed(seed)
    np.random.seed(seed)

    env = RPGGridEnv()
    item_indices = get_item_flag_indices(env)

    rewards, wins, steps_list, items_list = [], [], [], []
    for _ in range(eval_episodes):
        env.reset()
        total_reward = 0.0

        while not env.done:
            action = agent.select_action(env)
            _, reward, _, _, info = env.step(action)
            total_reward += reward

        rewards.append(total_reward)
        wins.append(100.0 if info["result"] == "win" else 0.0)
        steps_list.append(float(env.steps))
        items_list.append(float(count_collected_items(env, item_indices)))

    return {
        "mean_reward": float(np.mean(rewards)),
        "std_reward": float(np.std(rewards)),
        "win_rate": float(np.mean(wins)),
        "std_win_rate": float(np.std(wins)),
        "mean_steps": float(np.mean(steps_list)),
        "std_steps": float(np.std(steps_list)),
        "mean_items": float(np.mean(items_list)),
        "total_items": float(len(item_indices)),
    }
