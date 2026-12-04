class Student():
    pass
s=Student()
s.name='Michael'
print(s.name)
def set_age(self,age):
    self.age=age
from types import MethodType
s.set_age=MethodType(set_age,s)
s.set_age(20)
print(s.age)
s2=Student()
# s2.set_age(25)
def set_score(self,score):
    self.score=score
Student.set_score=set_score
s.set_score(100)
print(s.score)
s2.set_score(99)
print(s2.score)
# class Student(object):
#     __slots__ = ('name', 'age') # 用tuple定义允许绑定的属性名称
# >>> s = Student() # 创建新的实例
# >>> s.name = 'Michael' # 绑定属性'name'
# >>> s.age = 25 # 绑定属性'age'
# >>> s.score = 99 # 绑定属性'score'
# Traceback (most recent call last):
#   File "<stdin>", line 1, in <module>
# AttributeError: 'Student' object has no attribute 'score'

class Student(object):
     __slots__=('name','age')

s=Student()
s.name='Michael'
s.age=25
s.score=99


# >>> class GraduateStudent(Student):
# ...     pass
# ...
# >>> g = GraduateStudent()
# >>> g.score = 9999
class GraduatesStudent(Student):
    pass
g=GraduatesStudent()
g.score=9999
print(g.score)