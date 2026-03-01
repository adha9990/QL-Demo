# rl-gridworld-qlearning

使用 Q-Learning 演算法訓練 Agent 在格子世界（Gridworld）中找到終點。

## 環境介紹

地圖為 5×6 的格子世界：

```
🧱🧱🧱🧱🧱🧱
🧱😂🟩🟩🟩🧱
🧱🟩🟩🟩🟩🧱
🧱🟩🟩🏠🟩🧱
🧱🧱🧱🧱🧱🧱
```

| 符號 | 說明 |
|------|------|
| 🧱 | 圍牆（不可通行） |
| 🟩 | 空地 |
| 😂 | Agent 起點 |
| 🏠 | 目標終點（獎勵 +100） |

## 演算法

**Q-Learning**（Off-policy TD Control）

更新公式：

```
Q(s, a) = (1 - α) × Q(s, a) + α × (r + γ × max Q(s', :))
```

### 超參數

| 參數 | 值 | 說明 |
|------|----|------|
| `EPSILON` | 0.1 | 探索率，10% 機率隨機行動 |
| `ALPHA` | 0.1 | 學習率 |
| `GAMMA` | 0.9 | 折扣因子，對未來獎勵的重視程度 |

### 動作空間

| 動作編號 | 方向 |
|---------|------|
| 0 | 上 |
| 1 | 下 |
| 2 | 左 |
| 3 | 右 |

## 檔案結構

```
.
├── qlearning.py      # 主程式，訓練 Q-Learning Agent
├── environment.py    # 格子世界環境定義
└── README.md
```

## 執行方式

```bash
python qlearning.py
```

訓練共進行 80 個回合，每回合最多 40 步，結束後印出回合數、步數與得分。

## 學習重點

- **State**：將 Agent 的 (x, y) 座標編碼為單一整數 `x * cols + y`
- **Epsilon-Greedy**：平衡探索與利用，避免陷入局部最優
- **Q-table**：形狀為 `(state_num, 4)`，記錄每個狀態下各動作的期望報酬
- **Bellman Equation**：獎勵從終點以 GAMMA 為折扣率向起點反向傳播
