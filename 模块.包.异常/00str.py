while True:
    Name=input('请输入用户名：')
    if not len(Name)>=6 and len(Name)<=20 :
        print('请重新输入:必须6位到12位')
        continue
    ele =Name[0]
    if not ele.isalpha():
        print('有错')
        continue
    
    print('用户名合法')
    line0=Name
    张密='tangwei.txt'
    with open(张密,'w',encoding='utf-8') as 张密 :
        张密.write(Name)
    break

while True:
    Password=input('请输入密码')
    if len(Name)<6:
        print('密码至少6位')
        continue
    if Password.isdecimal():
        print('不能纯数字')
        continue
    if ' ' in Password :
        print('密码里面不能有空格')
        continue
    else :
        print('用户名合法')
    张密='tangwei.txt'
    with open(张密,'a',encoding='utf-8') as 张密 :
        张密.write(Password)
    break
        
print('创建成功')
    
    