"""浅拷贝 vs 深拷贝：关键不是"复制了几层"，而是"哪些对象被共享"。"""

import copy


print("=== 1. 赋值不是拷贝 ===")
a = [1, 2, [3, 4]]
b = a                      # 同一个对象
b.append(99)
print("a =", a)            # [1, 2, [3, 4], 99]
print("a is b:", a is b)   # True
print()

print("=== 2. 浅拷贝：只复制第一层容器 ===")
a = [1, 2, [3, 4]]
b = a.copy()               # 等价于 copy.copy(a) / a[:]
b.append(99)               # 新增元素，a 不受影响
b[0] = 100                 # 替换元素，a 不受影响
b[2].append(5)             # 改内层列表，a 被改了
print("a =", a)            # [1, 2, [3, 4, 5]]
print("b =", b)            # [100, 2, [3, 4, 5], 99]
print("a[2] is b[2]:", a[2] is b[2])   # True，内层对象共享
print()

print("=== 3. 深拷贝：递归复制所有层 ===")
a = [1, 2, [3, 4]]
b = copy.deepcopy(a)
b[2].append(5)
print("a =", a)            # [1, 2, [3, 4]]
print("a[2] is b[2]:", a[2] is b[2])   # False
print()

print("=== 4. 不可变对象：拷贝等于引用 ===")
s = "hello"
t = copy.deepcopy(s)
print("字符串 is 判断:", s is t)        # True，deepcopy 对不可变对象直接返回本身
n = 10
print("整数 is 判断:", n is copy.deepcopy(n))   # True

tup = (1, 2, 3)                         # 只含不可变元素
tup2 = copy.deepcopy(tup)
print("纯不可变元组 is 判断:", tup is tup2)      # True

tup3 = (1, 2, [3])                      # 含可变元素
tup4 = copy.deepcopy(tup3)
print("含可变元素元组 is 判断:", tup3 is tup4)   # False
print()

print("=== 5. 嵌套字典的经典坑 ===")
matrix = [[0] * 3] * 3                  # 三行指向同一个列表
matrix[0][0] = 1
print(matrix)                            # [[1,0,0],[1,0,0],[1,0,0]] —— 全被改了
safe = [[0] * 3 for _ in range(3)]      # 每行独立创建
safe[0][0] = 1
print(safe)                              # [[1,0,0],[0,0,0],[0,0,0]]
print()

print("=== 6. 循环引用：deepcopy 能处理，手写递归会栈溢出 ===")
node = {"name": "root"}
node["self"] = node
clone = copy.deepcopy(node)
print("clone['self'] is clone:", clone["self"] is clone)   # True
print("clone is node:", clone is node)                     # False
