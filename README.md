#  Isaac Sim RL: Physics-Based Multi-Agent Tactical Control

![Demo](assets/demo.gif)

##  Intellectual Property Disclaimer (版權聲明)
> **Note on Model Architecture / 關於模型架構**
>
> **[EN]** The core neural network definition (`model.py`) containing the **GRRL** algorithm has been redacted (replaced with a mock class) as it is part of an ongoing **Master's Thesis research**. This repository demonstrates the **system architecture**, **physics environment engineering**, and **reward logic**.
>
> **[TW]** 由於本專案涉及進行中的**碩士論文研究**，核心神經網路架構 (`model.py`) 與 **GRRL** 演算法已進行遮蔽處理（以 Mock 類別暫代）。本儲存庫主要展示**系統架構**、**物理環境建置**以及**獎勵函數邏輯**。

---

##  Project Overview (專案簡介)

### [English]
This project implements a **Sim-to-Real** verification platform for multi-robot collaboration using **NVIDIA Isaac Sim**. It solves the problem of dynamic tactical coordination in physical environments.

By integrating **Deep Reinforcement Learning (DRL)** with high-fidelity physics simulations, the agents successfully evolved a **"Focus Fire & Dynamic Cover"** strategy. They utilize local numerical superiority to maximize team survival rates against heuristic enemies.

### [中文]
本專案基於 **NVIDIA Isaac Sim** 高擬真物理引擎，實作多機器人協作對抗系統，旨在驗證 **Sim-to-Real (虛實整合)** 的前置演算法可行性。

透過深度強化學習 (DRL) 與物理模擬的結合，我們成功訓練代理人 (Agent) 在考慮慣性、摩擦與碰撞等物理限制下，自主發展出 **「集火攻擊 (Focus Fire)」** 與 **「動態掩護」** 策略，有效解決了多代理人在動態環境下的戰術決策問題。

---

##  Key Features (核心技術)

### 1. Physics-Driven Simulation (`grrl_env.py`)
* **[EN]** Built on **NVIDIA PhysX** to handle rigid body dynamics (inertia, collision, friction). Unlike grid-world RL, agents must control continuous velocity vectors under physical constraints.
* **[TW]** **物理驅動模擬**：不同於傳統的 Grid-world，本環境基於 **NVIDIA PhysX** 建構。Agent 必須學習控制剛體動力學 (Rigid Body Dynamics)，處理質量、慣性與碰撞邊界等真實物理問題。

### 2. Multi-Objective Reward Engineering
* **[EN]** Engineered a complex reward function to solve the **Sparse Reward** problem.
    * **Survival Priority**: Penalties for ally damage force agents to intercept threats.
    * **Distance Shaping**: Continuous feedback based on relative geometry.
* **[TW]** **多目標獎勵函數工程**：解決戰鬥場景中的**稀疏獎勵 (Sparse Reward)** 問題。
    * **生存優先**：引入「友軍受傷懲罰」與「擊殺效率獎勵」，迫使 Agent 在攻擊與掩護之間找到最佳平衡。
    * **距離塑形**：基於相對幾何位置提供連續回饋，加速收斂。

### 3. Heterogeneous Graph Observation
* **[EN]** Processes the battlefield as a dynamic graph.
    * **Nodes**: Robot states (HP, Cooldown, Velocity).
    * **Edges**: Differentiates between `Ally-Ally` (coordination) and `Ally-Enemy` (threat) relations.
* **[TW]** **異質圖特徵觀測**：將戰場視為動態變化的圖結構。
    * **節點 (Nodes)**：機器人狀態（血量、冷卻、速度向量）。
    * **邊 (Edges)**：實作異質關係，區分「友軍協同」與「敵軍威脅」的拓樸結構，使模型具備處理任意數量單位的擴充性。

---

##  Project Structure (專案結構)

```text
src/
├── configs.py      # Centralized Configuration (Dataclasses) / 參數配置
├── grrl_env.py     # Physics Environment & Reward Logic / 物理環境與邏輯
├── model.py        # Neural Network Interface (Mocked for IP) / 模型介面
└── agent_train.py  # Training Pipeline / 訓練流程
```
## Usage (使用說明)
# 1. Install dependencies / 安裝依賴
pip install -r requirements.txt

# 2. Run the training pipeline (Logic Demo) / 執行訓練流程 (邏輯演示)
python -m src.agent_train --mode train

## Author
Xuan-Kai Huang (黃瑄凱)

Role: Firmware / System Integration Engineer

Focus: Edge AI, Embedded Systems, Sim-to-Real Control

Contact: a251267411@gmail.com