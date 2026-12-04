# >>> def now():
# ...     print('2024-6-1')
# ...
# >>> f = now
# >>> f()
# 2024-6-1
def now():
    print('2024-6-1')
f=now
f()
# >>> now.__name__
# 'now'
# >>> f.__name__
# 'now'
print(now.__name__)
print(f.__name__)

# def log(func):
#     def wrapper(*args, **kw):
#         print('call %s():' % func.__name__)
#         return func(*args, **kw)
#     return wrapper
def log(func):
    def wrapper(*args,**kw):
        print('call %s():'%func.__name__)
        return func(*args, **kw)
    return wrapper
@log
def now():
    print('2024-6-1')
now()

def log(text):
    def decorator(func):
        def wrapper(*args, **kw):
            print('%s %s():' % (text, func.__name__))
            return func(*args, **kw)
        return wrapper
    return decorator
@log('execute')
def now():
    print('2024-6-1')

now()




import time, functools
def metric(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.time()
        # 执行原函数，接收返回值
        result = fn(*args, **kwargs)
        end = time.time()
        # 计算毫秒并打印
        print('%s executed in %s ms' % (fn.__name__, (end - start) * 1000))
        return result
    return wrapper

# 测试
@metric
def fast(x, y):
    time.sleep(0.0012)
    return x + y;

@metric
def slow(x, y, z):
    time.sleep(0.1234)
    return x * y * z;

f = fast(11, 22)
s = slow(11, 22, 33)
if f != 33:
    print('测试失败!')
elif s != 7986:
    print('测试失败!')
import functools

def log(text=None):
    # 真正接收函数的装饰器
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            print("begin call")
            # 如果传了参数就打印自定义文本
            if text is not None:
                print(text)
            result = fn(*args, **kwargs)
            print("end call")
            return result
        return wrapper

    # 判断调用方式：
    # 如果 text 是函数，说明是 @log 无参用法
    if callable(text):
        return decorator(text)
    # 否则是 @log("xxx") 带参用法，返回 decorator
    else:
        return decorator


# --------测试1：无参数 @log --------
@log
def f1():
    print("我是f1函数执行")

f1()
print("-" * 30)

# --------测试2：带参数 @log('execute') --------
@log('execute')
def f2():
    print("我是f2函数执行")

f2()
