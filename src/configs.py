from dataclasses import dataclass

@dataclass
class SystemConfig:
    """Configuration for Physics Simulation and RL Environment."""
    # Physics Settings
    PHYSICS_DT: float = 1.0 / 60.0
    CONTROL_DT: float = 0.1
    PHYSICS_SUBSTEPS: int = int(CONTROL_DT / PHYSICS_DT)
    MAX_EPISODE_STEPS: int = 400
    
    # Agent & Team Settings
    NUM_ALLIES: int = 3
    NUM_ENEMIES: int = 3
    TOTAL_AGENTS: int = 6
    
    # Graph Dimensions
    DIM_NODE_FEATURE: int = 32
    DIM_EDGE_FEATURE: int = 4
    
    # Combat Logic
    RADIUS_SIGHT: float = 12.0
    RADIUS_ATTACK: float = 2.0
    MAX_HP: float = 100.0
    COOLDOWN_FRAMES: int = 5
    
    # Reward Weights (The "Soul" of your thesis)
    REWARD_WIN: float = 50.0
    REWARD_LOSE: float = -50.0
    REWARD_KILL: float = 10.0
    PENALTY_ALLY_DAMAGE: float = -0.5      # Covering incentive
    PENALTY_HP_LOSS_RATE: float = -0.05    # Survival incentive

@dataclass
class TrainConfig:
    """Hyperparameters for Training Pipeline."""
    batch_size: int = 64
    gamma: float = 0.99
    lr: float = 1e-4
    epsilon_start: float = 1.0
    epsilon_min: float = 0.05
    epsilon_decay: float = 0.9995
    memory_capacity: int = 20000
    warmup_steps: int = 2000
    hidden_dim: int = 64