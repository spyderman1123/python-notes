n1 = 255
n2 = 1000
n3=hex(n1)
n4=hex(n2)
print(n3)
print(n4)
import math

def quadratic(a, b, c):
    discriminant=b*b-4*a*c
    if discriminant<0:
        return
    else:
        x1=(-b+math.sqrt(discriminant))/(2*a)
        x2=(-b-math.sqrt(discriminant))/(2*a)
        return x1,x2

# 测试:
print('quadratic(2, 3, 1) =', quadratic(2, 3, 1))
print('quadratic(1, 3, -4) =', quadratic(1, 3, -4))

if quadratic(2, 3, 1) != (-0.5, -1.0):
    print('测试失败')
elif quadratic(1, 3, -4) != (1.0, -4.0):
    print('测试失败')
else:
    print('测试成功')
