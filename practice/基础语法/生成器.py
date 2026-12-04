# g = (x * x for x in range(10))
# # print(next(g))
# # print(next(g))  
# for n in g:
#     print(n)

# def fib(max):
#     n, a, b=0,0,1
#     while n<max:
#         # print(b)
#         yield b
#         a,b=b,a+b
#         n=n+1
#     return 'done'
# print(list(fib(10)))
# f=fib(6)
# print(f)
# def odd():
#     print('step 1')
#     yield 1
#     print('step 2')
#     yield(3)
#     print('step 3')
#     yield(5)
# # print(next(odd()))
# # print(next(odd()))
# # print(next(odd()))
# g=odd()
# print(next(g))
# print(next(g))
# print(next(g))
# for n in fib(6):
#     print(n)
# g = fib(6)
# while True:
#      try:
#          x = next(g)
#          print('g:', x)
#      except StopIteration as e:
#         print('Generator return value:', e.value)
#         break       
def triangles():
    row=[1]
    while True:
        yield row
        new_row=[1]
        for i in range(len(row)-1):
            new_row.append(row[i]+row[i+1])
        new_row.append(1)
        row=new_row 

n = 0
results = []
for t in triangles():
    results.append(t)
    n = n + 1
    if n == 10:
        break

for t in results:
    print(t)

if results == [
    [1],
    [1, 1],
    [1, 2, 1],
    [1, 3, 3, 1],
    [1, 4, 6, 4, 1],
    [1, 5, 10, 10, 5, 1],
    [1, 6, 15, 20, 15, 6, 1],
    [1, 7, 21, 35, 35, 21, 7, 1],
    [1, 8, 28, 56, 70, 56, 28, 8, 1],
    [1, 9, 36, 84, 126, 126, 84, 36, 9, 1]
]:
    print('测试通过!')
else:
    print('测试失败!')
