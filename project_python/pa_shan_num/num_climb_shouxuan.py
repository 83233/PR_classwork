import random
from tqdm import tqdm
import numpy as np
#定义目标状态，通过移动0(代表空格)以达到目标状态 
GOAL_NUM = np.array([[1,2,3],[8,0,4],[7,6,5]])

def gene_num():
    num = ((random.sample(range(9),9)))
    num = np.array(num).reshape(3,3)
    return num
#该部分实现八数码问题的生成--numpy函数生成二维数组

def eval_num(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0:
                goal_position = np.where(state[i][j] == GOAL_NUM)
                distance += abs(i - goal_position[0][0]) + abs(j - goal_position[1][0])
    return distance
#该部分实现对八数码问题的评估值，仅考虑哈曼顿距离(实际上不合理)--有时间再优化

def hill_climb(state,qian_yi_i,qian_yi_j,change):
    if not(change):
        global current_score
        current_score = eval_num(state)
    blank_pos_array = np.where(state == 0)
    zero_row,zero_col = blank_pos_array[0][0],blank_pos_array[1][0]
    neighbors = []
    #neighbors = np.array([[1,1,1],[1,1,1],[1,1,1]])
    #这里的初始化防止因为后续未给neighbors赋值导致的tmp为空数组导致的报错
    #之所以不将state的值直接赋值是为了防止陷入局部极小值时tmp总是和num一致
    for i,j in [(0,1),(0,-1),(1,0),(-1,0)]:
        if i == (qian_yi_i)*(-1) and j == (qian_yi_j)*(-1):
            continue
        new_row,new_col = zero_row + i,zero_col + j
        if 0<=new_row<3 and 0<=new_col<3:
            new_state = state.copy()
            new_state[zero_row][zero_col],new_state[new_row][new_col] = new_state[new_row][new_col],new_state[zero_row][zero_col]
            next_score = eval_num(new_state)
            if next_score < current_score or next_score - current_score > 1:#定义最大搜索层，防止后续递归调用过多导致的栈溢出
                neighbors[:] = new_state[:]
                break
            if np.size(neighbors) == 0:#处理后续四个节点评估值无改进的情况--随机的选择一个后续节点
                change = 1
                new_state = hill_climb(new_state,i,j,change) 
                neighbors[:] = new_state[:]
    # if not(change):
        #处理后续四个节点评估值无改进的情况--随机的选择一个后续节点
    #     while 0<=new_row<3 and 0<=new_col<3:
    #     i,j = random_walk()
    #     new_row,new_col = zero_row + i,zero_col + j
    #     new_state[zero_row][zero_col],new_state[new_row][new_col] = new_state[new_row][new_col],new_state[zero_row][zero_col]
    #     neighbors[:] = new_state[:]
    return np.array(neighbors) 

#实现首选爬山法处理问题，首选爬山法随机的生成后续节点直到生成优于当前节点
#具体不同的问题需要不同的get_neighbors函数以实现

def same(arr_1,arr_2):
    for i in range(3):
        for j in range(3):
            if arr_1[i][j] != arr_2[i][j]:
                return 0
    
    return 1
#数组比较的函数.any处理不合预期，自己编写比较函数

from tqdm import tqdm
qian_yi_bu = np.array([[1,1,1],[1,1,1],[1,1,1]])
times = 0; end = 0
for i in tqdm(range(1000)):
    num = gene_num()
    for j in range(100):
        tmp = hill_climb(num,0,0,0)
        if same(qian_yi_bu,tmp):
            times += j+1
            break
        qian_yi_bu[:] = num[:]
        num[:] = tmp[:]
        
    if j == 99:
        times += j+1
    if eval_num(num) == 0:
        print('找到一个可能')
        print(tmp)
        break
print('搜索所需的相对时间为:',times/1000)
