

"""
闭包解释:
    概述:
    内部函数使用了外部函数的变量,这种写法称之为闭包
    格式:
    def 外部函数名(形参列表):
        使用外部函数的(局部)变量


        def 内部函数名(形参列表):
            使用外部函数的变量

        return 内部函数名


前提条件:
1.有嵌套. 外部函数嵌套内部函数
2.有引用. 内部函数使用外部函数变量
3.有返回. 外部函数中,返回 内部函数名(对象)

细节:
1.函数名 和 函数名()是两个概念,前者表示 函数对象, 后者表示 调用函数,获取返回值.

"""

def get_sum(a,b):
    return a+b
print(get_sum)
print(get_sum(a=10, b=20))


def fn_outer(num1):
    def fn_inner(num2):
        sum=num1+num2
        print(f'求和结果:{sum}')
    return fn_inner


fn_inner=fn_outer(10)
fn_inner(20)
print('-'*23)
fn_outer(100)(200)


def fn_outer(num1):
    def fn_inner(num2):
        sum=num1+num2
        print(f'求和结果:{sum}')
    return fn_inner


fn_inner=fn_outer(10)
fn_inner(1)
fn_inner(1)
fn_inner(1)

print('-'*23)


"""
案例:nonlocal关键字介绍

nonlocal:
    它是python内置的关键字,可以实现 在内部函数中 修改外部函数的 变量值.
"""



#需求:编号1个闭包,让内部函数访问外部函数的参数a=100,并观察结果.
# 1.定义外部函数.
def fn_outer():
    #2.定义外部函数的(局部)变量
    a=100
    #3.定义内部函数,访问外部函数的变量.

    def fn_inner():
        #4.在内部函数中修改外部函数的变量
        nonlocal a  #nonlocal:可以实现在内部函数中修改外部函数的变量值
        a=a+1
        #5.打印外部函数的变量
        print(f'a:{a}')
        #6.返回内部函数名(对象名)
    return fn_inner


if __name__ =='__main__':
    fn_inner=fn_outer()
    fn_inner()
    fn_inner()
    fn_inner()