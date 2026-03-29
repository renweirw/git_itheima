SourceName =input ('输入文件名：')
index=SourceName.rfind('.')
CopyName=SourceName[:index]+'[copy]'+SourceName[index:]

with open(SourceName,'r',encoding='UTF-8') as SourceFile,\
    open(CopyName,'w',encoding='UTF-8') \
        as CopyFile :
   
    line=SourceFile.readline()
    print(type(line))
        
print('打印完成')