import random
from tqdm import tqdm

def gene_queens():
    queens = ((random.sample(range(8),8)))
    return queens
#该部分实现八皇后问题的生成，list中只包含纵坐标，默认横坐标从0开始依次递增

def eval_queens(queens):
    score = 0
    for i in range(8):
        for j in range(i+1,8):
            if (queens[i] == queens[j]) or abs(queens[i] - queens[j]) == abs(i-j):
                score += 1
    return score
#该部分实现对八皇后问题的评估值，对于不成立方式，分数会加1,决策树的目的就是找到全局最小值

def hill_climbing(problem):
    current_state = problem
    current_score = eval_queens(current_state)
    neighbors = problem[:]
    for i in range(len(problem)):
        for j in range(len(problem)):
            if problem[i] != j:
                tmp = problem[:]
                tmp[i] = j
                next_score = eval_queens(tmp)
                if next_score < current_score:
                    neighbors = tmp
                    current_score = next_score
    
    return neighbors

#实现随机重启爬山法处理问题，具体不同的问题需要不同的函数以实现


#八皇后问题寻找neighbor状态
from tqdm import tqdm
times = 0; end = 0
for i in tqdm(range(1000)):
    queens = gene_queens()
    for j in range(100):
        tmp = hill_climbing(queens)
        if tmp[:] == queens [:]:
            times += j+1
            break
    queens = tmp[:]
    if j == 99:
        times += j+1
    if eval_queens(queens) == 0:
        print('找到一个可能')
        print(tmp)
        break
    else:
        queens = gene_queens()#在100次循环内未找到解的话会重新选择初始状态并开始搜索
print('搜索所需的相对时间为:',times/1000)

