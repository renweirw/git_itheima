# 创建列表
lst = [ele for ele in range(1, 101)]

# 切片 0:3  3:6 6:9
newL = [lst[ele:ele + 3] for ele in range(0, len(lst)) if ele % 3 == 0]
print(newL)