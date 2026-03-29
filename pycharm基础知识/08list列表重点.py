namelist=['sb','er','douwo']
name =namelist[1]
print(name)

namelist.append('cnm')
print(namelist)

namelist.pop(1)
print(namelist)
namelist.remove('cnm')
print(namelist)

namelist[1]='2sb'
print(namelist)
ele=namelist[0]
print(ele)

ele=namelist.index('2sb')
print(ele)
print('*'*50)
datalist=[1,2,3,4,5,6.8,6.6]
datalist.sort()
print(datalist)
datalist.sort(reverse=True)
print(datalist)

datalist.reverse()
print(datalist)

students=[['sb','2sb'],['n'+'m'+'哥们'+str(1)]]

student =students[1][0]
print(student)

import random
classroom=[[],[],[]]
teachers=['袁腾飞', '罗永浩', '俞敏洪', '李永乐', '王芳芳', '马云', '李彦宏', '马化腾']

for teacher in teachers:
    id=random.randint(0,2)
    class1 = classroom[id]
    
    class1.append(teacher)
    
print(classroom)
