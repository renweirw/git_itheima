# age=input('输入你的年龄')；
# if age>=18:
#     print("请进")
# else:
#     print("sb")
    
# holiday=input("输入你的假期：")
# if holiday=='圣诞节':
#     print('放假')
# elif holiday=='母亲节':
#     print("母亲放假")
# elif holiday=='元旦节':
#     print('元旦节放假')
# else :
#     print('不放假')
    
    
has_ticket=eval(input('请输入是否有车票：'))
knife_length=int(input('请输入刀的长度：'))
if has_ticket:
    if knife_length>20:
        print('不允许带入')
    else :
        print("可以进入")
else :
    print('不能进站，没有车票')
    
    