"""Konfiguracja hiperparametrów i scenariuszy eksperymentów E1-E3"""

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class QExperimentSpec:
    """Pojedyncza konfiguracja treningowa algorytmu Q-Learning"""

    name: str
    experiment_tag: str
    gamma: float
    item_reward: float = 5.0
    use_action_mask: bool = False


#Ustawienia eksperymentów
EPISODES = 3000
SEEDS: Tuple[int, ...] = (42, 101, 202, 303, 404)
BASELINE_EVAL_EPISODES = 500
BASELINE_SEED = 42
Q_EVAL_EPISODES = 100
EVAL_SEED_OFFSET = 500

#Hiperparametry Q-Learning
ALPHA = 0.2
EPS_START = 1.0
EPS_END = 0.02
EPS_DECAY = 0.9985

#Parametry agregacji i wykresów
ROLLING_WINDOW = 100
CONVERGENCE_THRESHOLD = 0.90
RESULTS_DIR_NAME = "results"
SUMMARY_CSV_NAME = "summary_results.csv"

#Zestaw scenariuszy badanych w E1, E2 i E3
BASE_Q_NAME = "Q-Learning (gamma=0.99, pelna nagroda)"

Q_EXPERIMENTS: Tuple[QExperimentSpec, ...] = (
    QExperimentSpec(
        name=BASE_Q_NAME,
        experiment_tag="E1 / E2 / E3",
        gamma=0.99,
        item_reward=5.0,
        use_action_mask=False,
    ),
    QExperimentSpec(
        name="Q-Learning (gamma=0.90)",
        experiment_tag="E2",
        gamma=0.90,
        item_reward=5.0,
        use_action_mask=False,
    ),
    QExperimentSpec(
        name="Q-Learning (gamma=0.50)",
        experiment_tag="E2",
        gamma=0.50,
        item_reward=5.0,
        use_action_mask=False,
    ),
    QExperimentSpec(
        name="Q-Learning (rzadkie nagrody, r_item=0)",
        experiment_tag="E3",
        gamma=0.99,
        item_reward=0.0,
        use_action_mask=False,
    ),
    QExperimentSpec(
        name="Q-Learning (maskowanie scian)",
        experiment_tag="E3",
        gamma=0.99,
        item_reward=5.0,
        use_action_mask=True,
    ),
)
