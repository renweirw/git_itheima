SourceFile = input('请输入文件名：')

index=SourceFile.rfind('.')

CopyFile=SourceFile[:index]+'[tangwei复印]'+SourceFile[index:]

SourceFile=open(SourceFile)
CopyFile=open(CopyFile,'w')

line =SourceFile.readline()

while line :
    CopyFile.write(line)
    line=SourceFile.readline()
    

SourceFile.close()
CopyFile.close()