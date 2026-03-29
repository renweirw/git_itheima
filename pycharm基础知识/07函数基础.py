# def say_hello2():
#     """
#     这是给林青霞打招呼的方法
#     :return:
#     """
#     print('hello 林青霞')

# 定义全局变量
m = 10

def func():
    # 使用global声明全局变量
    global m
    # 将m修改成20
    m = 30
    print("函数内部 m=", m)
    
func()
print("函数外部 m=", m) 