# class student(object):
#     pass
# bar=student()
# bar.name='Bart Simpson'
# print(bar)
# print(student)
# print(bar.name)
# class Student(object):
#     def __init__(self, name, score):
#         self.name = name
#         self.score = score
# class Student(object):
#     def __init__(self,name,score):
#         self.name=name
#         self.score=score

# >>> bart = Student('Bart Simpson', 59)
# >>> bart.name
# 'Bart Simpson'
# >>> bart.score
# 59
# bart=Student('Bart Simpson',59)
# print(bart.name)
# print(bart.score)
# print('-'*34)
# >>> def print_score(std):
# ...     print('%s: %s' % (std.name, std.score))
# ...
# >>> print_score(bart)
# Bart Simpson: 59
# def print_score(std):
#     print('%s: %s' % (std.name,std.score))
#     print_score(bart)
class Student(object):
    def __init__(self, name, score):
        self.name = name
        self.score = score
        
    def print_score(self):
        bart=Student('Bart Simpson',59)
        print('%s: %s' % (self.name, self.score))
    # def get_grade(self):
    #     if self.score >= 90:
    #         return 'A'
    #     elif self.score >= 60:
    #         return 'B'
    #     else:
    #         return 'C'
    def get_grade(self):
        if self.score>=90:
            return'A'
        elif self.score>=60:
            return'B'
        else:
            return'C'
        # 类外
bart =Student('Bart Simpson',59)
bart.print_score()
lisa = Student("Lisa", 88)
lisa.print_score()
print(lisa.name,lisa.get_grade())
print(bart.name,bart.get_grade())