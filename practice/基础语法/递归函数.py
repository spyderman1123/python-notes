# def fact(n):
#     return fact_iter(n, 1)

# def fact_iter(num, product):
#     if num == 1:
#         return product
#     return fact_iter(num - 1, num * product)
# print(fact(5))

# def fact(n):
#     if n == 1:
#         return 1
#     return n * fact(n-1)

# print('fact(1) =', fact(1))
# print('fact(5) =', fact(5))
# print('fact(10) =', fact(10))

def move(n,a,b,c):
    if n==1:
        print(a,'-->',c)
    else:
        move(n-1,a,c,b)
        #a移动b 借助c
        print(a,'-->',c)
        #把最大的盘子移动到C
        move(n-1,b,a,c)
        #把n-1个盘子从B移动到C 借助A
        
move(3,'A','B','C')


