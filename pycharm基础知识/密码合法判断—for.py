password = 'hhew2383dW_fkfE'
# 2.定义容器:保存所有的数字 字母 _
container = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_'
# 1.for循环遍历密码中每一个元素
for ele in password:
    # 2.判断每一个元素是否合法
    # 每一个元素  是否在容器中   @
    if ele not in container:
        print('密码不合法，不可包含%s' % ele)
        break
else:
	# 如果执行了break,就不会再执行else,密码合法就不会执行
    print('密码合法')
