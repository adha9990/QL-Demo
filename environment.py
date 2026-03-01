import copy

# 0空地,1墙，2人物，3蘋果，4雷電，5目的地
MAP = [
    [1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0],
    [1, 0, 4, 0, 0, 0, 0, 0, 0, 1, 0, 4, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 3, 1],
    [1, 0, 0, 0, 3, 1, 0, 0, 0, 1, 1, 1, 0, 1, 4, 1],
    [1, 4, 1, 4, 4, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 4, 1, 0, 0, 1],
    [1, 1, 1, 1, 0, 0, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0],
    [1, 1, 4, 0, 0, 0, 0, 0, 0, 1, 0, 4, 1, 1, 1, 1],
    [1, 0, 3, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0, 3, 1],
    [1, 1, 1, 0, 3, 1, 0, 0, 0, 1, 0, 0, 0, 1, 5, 1],
    [1, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 3, 0, 1, 1, 1],
    [1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 3, 4, 3, 0, 1, 0],
    [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
]

# 上下左右四个方向的坐标变化
DX = [-1, 1, 0, 0]
DY = [0, 0, -1, 1]

class EnvAgent:
    def __init__(self):
        self.map = copy.deepcopy(MAP) # 地图
        self.x = 1 # x坐标
        self.y = 1 # y坐标
        self.step = 0 # 走了多少步
        self.total_reward = 0 # 获得多少奖励
        self.is_end = False # 游戏是否结束
    # 根据指令，更新坐标，计算奖励
    def interact(self, action):
        assert self.is_end is False
         # 新坐标
        new_x = self.x + DX[action]
        new_y = self.y + DY[action]
        new_pos = self.map[new_x][new_y]

        # 每走一步扣分，鼓励更快地找到目的地
        reward = self.step * -0.001
        if new_pos == 1: # 墙壁不可走，坐标不变
            return reward
        self.step += 1

        if new_pos == 3:
            self.map[new_x][new_y] = 0
            reward += 50
        elif new_pos == 4:
            self.map[new_x][new_y] = 0
            reward += -50
        elif new_pos == 5:
            self.map[new_x][new_y] = 0
            reward += 1000
            self.is_end = True

        self.x = new_x
        self.y = new_y
        self.total_reward += reward
        return reward
    
    @property
    def state_num(self): # 状态数
        rows = len(self.map)
        cols = len(self.map[0])
        return rows * cols
    
    @property
    def present_state(self): # 当前的状态
        cols = len(self.map[0])
        return self.x * cols + self.y
    
    def print_map(self): # 打印地图
        p_map = copy.deepcopy(self.map)
        p_map[self.x][self.y] = 2
        vdict = {0:"🟩", 1:"🧱", 2:"😂", 3:"🍗", 4:"⚡", 5:"🏠"}
        str_map = '\n'.join([''.join([vdict[i] for i in line]) for line in p_map])
        print(str_map)

if __name__ == "__main__":
    e = EnvAgent()
    e.print_map()