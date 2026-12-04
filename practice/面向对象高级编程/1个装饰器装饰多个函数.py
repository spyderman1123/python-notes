"""
案例: 演示带参数的装饰器.
记忆:
     1. 1个装饰器的参数有且只能有1个.
     2. 如果装饰器有多个参数,可以在该装饰器的外边在包裹一层,把该装饰器当作其内部函数 返回即可

"""
#需求:定义1个既能装饰减法,又能装饰加法的装饰器，即：带有参数的装饰器.
#1. 定义装饰器
# def logging(flag):

def my_decorator(fn_name):
    def fn_inner(a, b):
        #1.2增加额外功能.
        if fn_name.__name__ == 'get_sum':
            print('正在努力计算[加法]中...')
        elif fn_name.__name__ == 'get_sub':
            print('正在努力计算[减法]中...')
        #1.3有引用.
        return fn_name(a, b)
    #1.4有返回
    return fn_inner


#2.定义原函数,表示:加法运算.
# @logging('+')
@my_decorator
def get_sum(a, b):
    return a+b

#3.定义原函数，表示：减法法运算
# @logging('-')
@my_decorator
def get_sub(a, b):
    return a-b

print(get_sum(10,20))
print('-'*23)
print(get_sub(10,20))


  # def fn_inner(a,b):
    #     #1.2增加额外功能.
    #     if flag=='+':
    #          print('正在努力计算[加法]中...')
    #     elif flag=='-':
    #         print('正在努力计算[减法]中...')
    #     #1.3有引用.
    #     return fn_name(a,b)
    # #1.4有返回
    # return fn_inner


def logging(flag):
 def my_decorator(fn_name):
    def fn_inner(a, b):
         #1.2增加额外功能.
            if flag=='+':
                 print('正在努力计算[加法]中...')
            elif flag=='-':
                print('正在努力计算[减法]中...')
            #1.3有引用.
            return fn_name(a,b)
        #1.4有返回
    return fn_inner
 return my_decorator
        


#2.定义原函数,表示:加法运算.
@logging('+')
# @my_decorator
def get_sum(a, b):
    return a+b

#3.定义原函数，表示：减法法运算
@logging('-')
# @my_decorator
def get_sub(a, b):
    return a-b

print(get_sum(10,20))
print('-'*23)
print(get_sub(10,20))



"""
1.编写多个装饰器的代码过程是?
  离函数最近的装饰器先装饰,然后外面的装饰器再进行装饰
  由内而外的装饰过程。

2.编写带有参数的装饰器代码的过程是？
   使用带有参数的装饰器，其实是在装饰器外面又包裹了一个函数，
   使用该函数接收参数，返回装饰器。
"""