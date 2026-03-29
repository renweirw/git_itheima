def funa(a) :
    if (a==1):
        return 1
    else :
        return a*funa(a-1)
    
b=funa(5)
print(b)
    
    