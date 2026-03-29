# 1.我们出拳  定义变量保存用户输入
# my = int(input('请输入出拳:'))

# 2.电脑随机出拳 (假定电脑出石头)
# com = 1

# # 3.判断胜负
# if (my==3 and com==1):
#     # 用户胜利
#     print('用户胜利,my=%d,com=%d'%(my,com))
# elif my==com:
#     print('平局,决战到天亮')
# else:
#     print('电脑胜利,my=%d,com=%d'%(my,com))
    

import random
a=int(input('请输入数字：'))

com=random.randint(1,3)

print("a的值是：%d和com的值：%d"%(a,com))