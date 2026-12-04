class Student(object):
    def __init__(self, __name, __score):
        self.__name = __name
        self.__score = __score
        
    def print_score(self):
        # bart=Student('Bart Simpson',59)
        print('%s: %s' % (self.__name, self.__score))
    def get_grade(self):
        if self.__score>=90:
            return('A')
        elif self.__score>=60:
            return('B')
        else:
            return('C')
    def get_name(self):
        return self.__name
    def get_score(self):
        return self.__score
    def set_score(self, score):
        self.__score = score
bart=Student('Bart Simpson',59)
# bart.print_score()
# lisa=Student('lisa',99)
# print(lisa.score)
# print(bart.score)
# print(lisa.name,lisa.get_grade())
# print(bart.name,bart.get_grade())
# print(lisa.get_grade())
print(bart.get_name())
bart.set_score(90)
print(bart.get_score())
print(bart._Student__name)
bart.__name = 'New Name'
print(bart.__name)
#课后练习


class Student(object):
    def __init__(self, name, gender):
        self.name = name
        self.__gender = gender


    def get_gender(self):
        return self.__gender

    def set_gender(self,gender):
        if gender in ('male' , 'female'):
            self.__gender=gender
        else:
            raise ValueError("gender只能是male或者female")


# 测试:
bart = Student('Bart', 'male')
if bart.get_gender() != 'male':
    print('测试失败!')
else:
    bart.set_gender('female')
    if bart.get_gender() != 'female':
        print('测试失败!')
    else:
        print('测试成功!')
