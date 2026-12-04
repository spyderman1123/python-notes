def normalize(name):
    return name[0].upper()+name[1:].lower()
L1=['amad','LISA','barT']
L2=list(map(normalize,L1))
print(L2)

def normalize(name):
    return name.capitalize()
L1=['amad','LIZA','barT']
L2=list(map(normalize,L1))
print(L2)


print('------------------')

from functools import reduce
def prod(L):
    return reduce(lambda x,y:x*y ,L)
print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')


print("------------------")
from functools import reduce
def str2float(s):
    def char2num(ch):
        return{'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}[ch]
    def fn(x,y):
        return x*10+y
    if'.'in s:
        int_str,dec_str=s.split('.')
    else:
        int_str,dec_str=s,''
    int_num=reduce(fn,map(char2num,int_str))
    dec_num=reduce(fn,map(char2num,dec_str))/(10**len(dec_str))
    return int_num+dec_num
# print('str2float(\'123.456\')=', str2float('123.456'))
print('str2float(\'123.456\')=',str2float('123.456'))
if abs(str2float('123.456')-123.456)<0.00001:
    print('测试成功')
else:
    print('测试失败')
# if abs(str2float('123.456')-123.456)<0.00001:
#     print('测试成功')
# else:
#     print('测试失败')


