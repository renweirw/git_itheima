def sb():
    print('sb')


while True:
    print('*' * 50)
    print('欢迎使用[名片管理系统]V1.0')
    print()
    print('1.新建名片')
    print('2.显示名片')
    print('3.查询名片')
    print()
    print('0.退出系统')
    print('*' * 50)
    type = int(input('请输入执行的操作:'))
    
    if type==1:
        print("打印错误")
        
    elif type ==0:
        print('你牛逼')
        
    elif type ==3:
        sb()
        break
    else :
        print('输入错误')
    
    
    