L=['Michael','Sarah','Tracy','Bob','Adam']
print(L[0:3])
print(L[-5:])
L1=list(range(100))
print(L1[:10])
print(L1[-10:])
print(L1[10:20])
print(L1[:10:2])
print(L1[::5])
print(L1[:])
print((0,1,2,3,4,5)[1:3])
print('ABCDEFG'[:3])
print('ABCDEFG'[::2])
S = "hello, world"
print("S[:5] =", S[:5])
print("S[7:] =", S[7:])
def trim(s):
    if s=='':
        return ''
    else:
        while s[:1]==' ':
            s = s[1:]
            while s[-1:]==' ':
                s=s[:-1]
    return s
print(trim('hello   '))
print(trim('  hello'))
print(trim('  hello  '))
print(trim('  hello  world  '))
print(trim(''))

# 测试:
if trim('hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello') != 'hello':
    print('测试失败!')
elif trim('  hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello  world  ') != 'hello  world':
    print('测试失败!')
elif trim('') != '':
    print('测试失败!')
elif trim('    ') != '':
    print('测试失败!')
else:
    print('测试成功!')
