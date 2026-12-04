"""
案例:演示多个装饰器装饰1个函数.

记忆:
     多个装饰器装饰1个原函数,是按照由内向外的顺序来装饰的.
     但如果你要是用装饰器的写法来做,看到的效果是从上往下执行的



"""


#需求:发表评论的,需要登录,在验证验证码，请用所学，模拟该功能。
#1.定义装饰器，表示登录
def check_login(fn_name):
    #1.1定义内部函数
    def fn_inner():
        #1.2额外功能
        print('校验登录!')
        #1.3用引用.
        fn_name()
        #1.4返回内部函数
    return fn_inner

#2.定义装饰器,表示:验证验证码
def check_code(fn_name):
    #2.1定义内部函数
    def fn_inner():
        #2.2额外功能
        print('校验验证码!')
        #2.3有引用.
        fn_name()
        #2.4有返回
    return fn_inner


#3.定义原函数，表示发表评论
# @check_code
# @check_login
def comment():
    print('发表评论')

#4.测试.
#4.1传统写法.
comment=check_code(comment)
comment=check_login(comment)
comment()
# 校验登录!
# 校验验证码!
# 发表评论
#传统写法由内向外装饰(由下往上打印)

#4.2语法糖
# comment()