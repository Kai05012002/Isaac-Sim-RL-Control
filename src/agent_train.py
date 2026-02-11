import argparse
import torch
import numpy as np
from src.grrl_env import GRRLEnv
from src.configs import TrainConfig
from src.model import CenterGAT_QNet

def main():
    parser = argparse.ArgumentParser(description="Isaac Sim RL Trainer")
    parser.add_argument("--mode", type=str, default="train", choices=["train", "eval"])
    parser.add_argument("--headless", action="store_true", help="Run simulation without GUI")
    args = parser.parse_args()

    # Initialize Config
    cfg = TrainConfig()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    
    # Initialize Environment
    # Note: In real execution, World() is passed from Isaac Sim's SimulationApp
    env = GRRLEnv(world=None) 

    # Initialize Model (Mock)
    model = CenterGAT_QNet(
        in_dim=32, 
        hid_dim=cfg.hidden_dim, 
        n_layers=2, 
        n_actions=5
    ).to(device)

    print(f"\n>>> Starting Pipeline in [{args.mode}] mode")
    print(f">>> Device: {device}")
    print(f">>> Model Architecture: {model}")

    # Mock Training Loop
    obs, _ = env.reset()
    for step in range(10):
        # Fake forward pass
        # x = torch.tensor(obs['node_features']).unsqueeze(0).to(device)
        # q_values = model(x, None) 
        print(f"Step {step}: Simulation running...")

if __name__ == "__main__":
    main()