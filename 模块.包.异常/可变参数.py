# def func(*args):
#     print(args)#(10,20,30)

# t = (10,20,30)
# # 传递元组
# func(*t)
def func(**kwargs):
    print(kwargs)

d = {'name':'张三', 'age':40}
# 传递字典给可变参数kwargs
func(**d)