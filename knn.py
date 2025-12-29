import numpy as np

def cul_distance(x1,x2,y1,y2,z1,z2):
    return np.sqrt((x1-x2)**2 +(y1-y2)**2 +(z1-z2)**2)

def knn_classifier(training_data,target_data,new_data,k):
    distances = []
    for i in range(len(training_data)):
        distance = cul_distance(training_data[i][0],new_data[0],
                                training_data[i][1],new_data[1],
                                training_data[i][2],new_data[2],)
        distances.append((distance,target_data[i]))
    distances.sort(key=lambda x:x[0])
    neighbors = distances[:k]
    class_count = {}
    for neighbor in neighbors:
        label = neighbor[1]
        if label in class_count:
            class_count[label] += 1
        else:
            class_count[label] = 1
    sorted_cls_counts = sorted(class_count.items(),key=lambda x:x[1],reverse=True)
    return sorted_cls_counts[0][0]

X_train = [
    [45,2,9], [21,17,5], [54,9,11],[39,0,31],
    [5,2,57], [3,2,65], [6,4,21], [2,3,55],
    [7,46,4], [9,39,9], [9,38,2], [8,34,17]]
X_train = np.array(X_train)
target_data = ["喜剧片", "喜剧片", "喜剧片", "喜剧片", 
               "动作片", "动作片", "动作片", "动作片", 
               "爱情片", "爱情片", "爱情片", "爱情片"]
#以下输入中new_data即为测试集
new_data = [50,10,20]

k = 3
pre_class_k3 = knn_classifier(X_train,target_data,new_data,k)
print(f'当K=3时,电影唐人街探案属于{pre_class_k3}类别')

k = 5
pre_class_k5 = knn_classifier(X_train,target_data,new_data,k)
print(f'当K=5时,电影唐人街探案属于{pre_class_k5}类别')
'''
当k较小时，分类边界更加的不规则，分类的依据更多的考虑样本的细节，
当k较大时，分类边界更加平滑和稳定，但是不一定就能取到最完美的结果
'''