# from enum import Enum

# Month = Enum('Month', ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'))
from enum import Enum
Month =Enum('Month',('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'))
# for name, member in Month.__members__.items():
#     print(name, '=>', member, ',', member.value)
for name, member in Month.__members__.items():
    print (name, '=>',member,',',member.value)

from enum import Enum ,unique
@unique
class Weekday(Enum):
    Sun=0
    Mon=1
    Tue = 2
    Wed = 3
    Thu = 4
    Fri = 5
    Sat = 6


day1=Weekday.Mon
print(day1)
print(Weekday.Tue)
print(Weekday['Tue'])
print(Weekday.Tue.value)
print(day1==Weekday.Mon)
print(day1==Weekday.Tue)
print(Weekday(1))
print(day1 == Weekday(1))
# print(Weekday(7))
# >>> for name, member in Weekday.__members__.items():
# ...     print(name, '=>', member)
for name,member in Weekday.__members__.items():
    print(name,'=>',member)

 #课后练习
from enum import Enum, unique
@unique
class Gender(Enum):
    Male = 0
    Female = 1

class Student(object):
    def __init__(self, name, gender):
        self.name = name
        if not isinstance(gender, Gender):
            raise TypeError("gender必须是Gender枚举类型，例如 Gender.Male")
        self.gender = gender

# 测试:
bart = Student('Bart', Gender.Male)
if bart.gender == Gender.Male:
    print('测试通过!')
else:
    print('测试失败!')
