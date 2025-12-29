import random
from tqdm import tqdm
import numpy as np

derta_E = 1

def gene_queens():
    queens = ((random.sample(range(8),8)))
    return queens
#该部分实现八皇后问题的生成，list中只包含纵坐标，默认横坐标从0开始依次递增

def eval_queens(queens):
    score = 1 #这里对score进行修改方便概率求值
    for i in range(8):
        for j in range(i+1,8):
            if (queens[i] == queens[j]) or abs(queens[i] - queens[j]) == abs(i-j):
                score += 1
    return score
#该部分实现对八皇后问题的评估值，对于不成立方式，分数会加1,决策树的目的就是找到全局最小值

def sim_annealing(problem):
    current_state = problem
    current_score = eval_queens(current_state)
    hui_su = 1
    tmp = problem[:];neighbors = problem[:]
    for i in range(len(problem)):
        for j in range(len(problem)):
            if problem[i] != j:
                tmp = problem[:]
                tmp[i] = j
                next_score = eval_queens(tmp)
                hui_su = 1/(np.exp(next_score));suiji_pandaun = random.random()
                if next_score < current_score or hui_su > suiji_pandaun:
                    neighbors = tmp
                    current_score = next_score
                else:
                    continue

    return neighbors



#实现模拟退火算法,以某种概率允许下坡操作--目前采取指数级的下降方式



from tqdm import tqdm
times = 0; end = 0
queens = gene_queens()
for i in tqdm(range(1000)):
    for j in range(100):#限制最深搜索层数-100
        tmp = sim_annealing(queens)
        # if tmp[:] == queens [:]:
        #     times += j+1
        #     break
        if eval_queens(queens) == 1:
            times += j+1
            break
    queens = tmp[:]
    if j == 99:
        times += j+1
    if eval_queens(queens) == 1:
        print('找到一个可能')
        print(tmp)
        break
print('搜索所需的相对时间为:',times/1000)