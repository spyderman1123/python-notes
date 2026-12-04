"""
案例:装饰器入门.
概述/作用:
         它的本质是一个闭包函数,目的是在不改变原有函数的基础上,对其功能做增强.
         大白话:装修队在不改变房屋结构的情况下,对房屋做装饰(功能增强)
前提条件:
    1.有嵌套.
    2.有引用.
    3.有返回.
    4.有额外功能.
装饰器的用法:
    格式1:传统写法。
       装饰后的函数名=装饰器名(被装饰的原函数名)
       装饰后的函数名()
    格式2:语法糖.
        在要被装饰的原函数上,直接写@装饰器名,之后直接调用原函数即可.

"""
#需求: 在发表评论之前，都需要先登录
#1.定义外部函数,形参列表 要被装饰的函数名(对象)

def check_login(fn_name):
    #1.1定义内部函数
    def fn_inner():        #有嵌套
        #1.2额外功能
        print('检验登录... 登陆成功!')

        #1.3访问原函数,即:外部函数的引用.

        fn_name()        #有引用

        #1.4返回内部函数对象

    return fn_inner      #有返回

#2.定义函数，表示发表评论
@check_login
def comment():
    print("发表评论")

@check_login
def payment():
    print('充值中...')


#3.测试.
#3.1传统方式.
# comment=check_login(comment)
# comment()
comment()
print('-'*23)
#3.2语法糖
# payment=check_login(payment)
# payment()
payment()
print('-'*23)

"""
案例:装饰器装饰_无参无返回的原函数保持一致.

细节:
     装饰器的内部函数格式和被装饰的原函数保持一致.
     即:原函数是无参无返回的,则装饰器的内部函数也必须是无参无返回的.
        原函数有参有返回,则装饰器的内部函数也必须是有参有返回的.

"""
#需求:定义无参无返回值的get_sum()求和函数,在不改变其代码的基础上,添加友好提示:正在努力计算中...
#1.定义装饰器.
def my_decorator(fn_name):
    #1.1定义内部函数，其格式必须和被装饰器原函数保持一致。
    def fn_inner():               #有嵌套
        #1.2添加提示信息(额外功能)
        print('正在努力计算中...') #有额外功能
        #1.3调用原函数。
        fn_name()                 #有引用
    #1.4返回内部函数(对象)
    return fn_inner               #有返回

#2.定义原函数.
@my_decorator
def get_sum():
    a=10
    b=20
    sum=a+b
    print(f'sum求和结果:{sum}')

#3.测试。
#3.1传统方式
# get_sum=my_decorator(get_sum)
# get_sum()

#3.2语法糖
get_sum()
print('-'*23)



#需求:定义无参无返回值的get_sum()求和函数,在不改变其代码的基础上,添加友好提示:正在努力计算中...
 #1.定义装饰器.

def my_decorator(fn_name):
    #1.1定义内部函数
    def fn_inner(x,y):
        #1.2额外功能
        print('正在努力计算中...')
        #1.3调用原函数.
        fn_name(x,y)
        #1.4返回内部函数
    return fn_inner


@my_decorator
def get_sum(a,b):
    sum=a+b
    print(f'sum求和结果:{sum}')

#3.测试.
#3.1传统方式
# get_sum=my_decorator(get_sum)
# get_sum(x=10,y=20)
#3.2语法糖
get_sum(x=10, y=20)
print('-'*23)




#需求:定义无参有返回值的get_sum求和函数，在不改变其代码的基础上，添加友好提示:正在努力计算中...
#1.定义装饰器
def my_decorator(fn_name):
    #1.1定义内部函数
    def fn_inner():
        #1.2额外功能
        print('正在努力加载中...')
        #1.3有引用.
        return fn_name()
    #1.4有返回,把内部函数对象作为外部函数的执行结果进行返回.

    return fn_inner
#2.定义原函数(即:要被装饰的函数)
def get_sum():
    a=11
    b=22
    return a+b

#3.测试
#3.1传统写法.
get_sum=my_decorator(get_sum)
sum=get_sum()
print(f'求和结果:{sum}')

print('-'*23)



#需求:定义有参有返回值的get_sum的求和函数,在不改变其代码的基础上，添加友好提示:正在努力计算中...
#1.定义装饰器
def my_decorator(fn_name):
    #1.1定义内部函数
    def fn_inner(x,y):
        #1.2额外功能
        print('正在努力计算中...')
        #1.3有引用
        return fn_name(x,y)
        #1.4有返回，把内部函数对象作为外部函数的执行结果进行返回.
    return fn_inner


#2.定义原函数(即:要被装饰的函数)
@my_decorator
def get_sum(a,b):
    return a+b

#3.测试
#3.1传统写法
# get_sum=my_decorator(get_sum)
# sum=get_sum(10,20)
# print(f'求和结果:{sum}')
#3.2装饰器写法
print(get_sum(10,20))




print('-'*23)



#需求:定义1个可以计算多个数据和字典value值和的函数,并给其友好提示.
#1.定义装饰器

def my_decorator(fn_name):
    #1.1定义内部函数

    def fn_inner(*args,**kwargs):
        #1.2额外功能.
        print('正在努力就算中...')
        #1.3调用原函数.
        return fn_name(*args,**kwargs)
        #1.4返回内部函数对象.
    return fn_inner
#2定义原函数
@my_decorator
def get_sum(*args,**kwargs):
    """
    :param args:数字列表
    :param kwargs:字典,键是字符串,值是数字
    :return: 结果之和.
    """
    # #2.1定义求和变量.
    # sum=0
    # #2.2遍历元组,获取每个元素,求和.
    # for i in args:
    #     sum+=i
    # #2.3 遍历字典,获取每个值.
    # for v in kwargs.values():
    #     sum+=v
    # #2.4返回结果
    # return sum

    return sum(args)+sum(kwargs.values())


#3.测试.
sum_result = get_sum(1,2,3,a=4,b=5,c=6)
print(sum_result)
# my_dict={'a':3,'b':4,'c':5}
# sum2=sum(my_dict.values())
# print(sum2)
