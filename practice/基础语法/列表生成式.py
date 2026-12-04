List = list(range(1,11))

print(List)
L=[x*x for x in range(1,11)]
L1=[x*x for x in range(1,11)if x%2==0]
L2=[m+n for m in 'ABC'for n in 'XYZ']
print(L)
print(L1)
print(L2)
import os
print([d for d in os.listdir('.')])
d={'x':'A','y':'B','z':'C'}
for k,v in d.items():
    print(k,'=',v)
list1=[k+ '=' +v for k,v in d.items()]
print(list1)
L = ['Hello', 'World', 'IBM', 'Apple']
list2=[s.lower() for s in L]

print(list2)

L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [s.lower()for s in L1 if isinstance(s,str)]

# 测试:
print(L2)
if L2 == ['hello', 'world', 'apple']:
    print('测试通过!')
else:
    print('测试失败!')

