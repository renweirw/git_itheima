try:
    a = 1 / 0

    b = [1, 2]
    c = b[4]
except IndexError:
    print("indexerror 错误逻辑")
# except ZeroDivisionError as error:
#     print({error})  # 外面用双引号，里面用{}
except Exception as error:
    print({error})
