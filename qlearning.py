import numpy as np
import time
from environment import EnvAgent

EPSILON = 0.1
ALPHA = 0.1
GAMMA = 0.9
# np.random.seed(0)

# epsilon-greedy策略选择动作
def epsilon_greedy(Q, state):
    if (np.random.uniform() > 1 - EPSILON) or ((Q[state, :] == 0).all()):
        action = np.random.randint(0, 4)  # 0~3
    else:
        action = Q[state, :].argmax()
    return action

e = EnvAgent()
Q = np.zeros((e.state_num, 4))

# 记录每次训练的步数、得分和epsilon值
epoch_data = []
best_step = 9999999999
best_score = -9999999999
best_step_epoch = -1
best_score_epoch = -1
all_best_epoch = -1

for i in range(1000):
    e = EnvAgent()
    while (e.is_end is False) and (e.step < 10000):
        action = epsilon_greedy(Q, e.present_state)
        state = e.present_state
        reward = e.interact(action)
        new_state = e.present_state
        Q[state, action] = (1 - ALPHA) * Q[state, action] + ALPHA * (reward + GAMMA * Q[new_state, :].max())
        # print('步数:', e.step)
        # e.print_map()
        # time.sleep(0.001)
    
    # 记录最佳步数和得分
    if e.is_end:
        if best_step > e.step and best_score < e.total_reward:
            all_best_epoch = i
        if best_step > e.step:
            best_step = e.step
            best_step_epoch = i
        if best_score < e.total_reward:
            best_score = e.total_reward
            best_score_epoch = i
    
    epoch_data.append((e.step, e.total_reward, EPSILON))
    print(f'次数: {i + 1}',
          f'抵達終點? { "是" if e.is_end else "否"}',
          f'步数: {e.step}',
          f'得分: {f"{e.total_reward:.0f}"}',
          f'epsilon: {EPSILON:.4f}',
        )
    
    EPSILON = max(0.01, EPSILON * 0.9995)  # epsilon衰减
    # time.sleep(2)

print(f'最短步數: {best_step}，出现在第 {best_step_epoch + 1} 次, 步數: {epoch_data[best_step_epoch][0]}, 得分: {epoch_data[best_step_epoch][1]:.0f}')
print(f'最高得分: {best_score:.0f}，出现在第 {best_score_epoch + 1} 次, 步數: {epoch_data[best_score_epoch][0]}, 得分: {epoch_data[best_score_epoch][1]:.0f}')