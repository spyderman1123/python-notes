def f(x):
    return x*x
r=map(f,[1,2,3,4,5,6,7,8,9])
print(list(r))
print(list(map(f,[1,2,3,4,5,6,7,8,9])))
from functools import reduce
def add(x,y):
    return x+y
print(reduce(add,[1,2,3,4,5,6,7,8,9]))
print("----------------------")
def fn(x,y):
    return x*10+y
print(reduce(fn,[1,2,3,4,5,6,7,8,9]))
print("----------------------")
def char2num(s):
    digits={'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
    return digits[s]
print(reduce(fn,map(char2num,'13579')))

print("---------------------")
DIGITS = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9}
def str2int(s):
    def fn(x,y):
        return x*10+y
    def char2num(s):
        return DIGITS[s]    
    return reduce(fn,map(char2num,s))
print(str2int('13579'))

print("---------------------")
DIGITS={'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}
def char2num(s):
    return DIGITS[s]
def str2int(s):
    def fn(x,y):
        return x*10+y
    return reduce(lambda x,y:x*10+y,map(lambda ch:char2num(ch),s))
print(str2int('13579'))

# 课后练习
def normalize(name):
    return name.capitalize()

# 测试:
L1 = ['adam', 'LISA', 'barT']
L2 = list(map(normalize, L1))
print(L2)


from functools import reduce

def prod(L):
    return reduce(lambda x, y: x * y, L)

print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')


from functools import reduce


# def str2float(s):
#     # 字符转数字的映射函数
#     def char2num(ch):
#         return {'0':0, '1':1, '2':2, '3':3, '4':4,
#                 '5':5, '6':6, '7':7, '8':8, '9':9}[ch]

#     # reduce合并数字列表
#     def fn(x, y):
#         return x * 10 + y

#     # 分割整数、小数部分
#     if '.' in s:
#         int_str, dec_str = s.split('.')
#     else:
#         int_str, dec_str = s, ''

#     # 处理整数部分
#     int_num = reduce(fn, map(char2num, int_str))
#     # 处理小数部分
#     dec_num = reduce(fn, map(char2num, dec_str)) / (10 ** len(dec_str))

#     return int_num + dec_num


# print('str2float(\'123.456\') =', str2float('123.456'))
# if abs(str2float('123.456') - 123.456) < 0.00001:
#     print('测试成功!')
# else:
#     print('测试失败!')
print("---------------------")
def str2float(s):
    def char2num(ch):
        return {'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}[ch]
    def fn(x,y):
        return x*10+y
    if '.' in s:
        int_str, dec_str=s.split('.')
    else:
        int_str, dec_str=s,''
    int_num=reduce(fn,map(char2num,int_str))
    dec_num=reduce(fn,map(char2num,dec_str))/(10**len(dec_str))
    return int_num+dec_num
print('str2float(\'123.456\') =', str2float('123.456'))
if abs(str2float('123.456') - 123.456) < 0.00001:
         print('测试成功!')
else:
        print('测试失败!')

from functools import reduce

def prod(L):
  return reduce(lambda x,y:x*y,L)

print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')
