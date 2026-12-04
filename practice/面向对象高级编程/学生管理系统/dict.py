from student import Student
s1=Student(name='德华', gender='男', age=81, phone='111', desc='刻骨铭心')
print(s1)

my_dict=s1.__dict__
print(my_dict)
print(type(my_dict))
print('-'*23)

s1=Student(name='德华', gender='男', age=81, phone='111', desc='刻骨铭心')
s2= Student(name='兰陵王', gender='男', age=22, phone='222', desc='会隐身')
s3= Student(name='吕布', gender='男', age=40, phone='333', desc='老是空大')
stu_list=[s1,s2,s3]

list_dict=[stu.__dict__ for stu in stu_list]
print(list_dict)
print('-'*23)

my_dict={'name':'德华', 'gender':'男', 'age':81, 'phone':'111', 'desc':'刻骨铭心'}
s5=Student(my_dict['name'],my_dict['gender'],my_dict['age'],my_dict['phone'],my_dict['desc'])
print(s5)
print(type(s5))
print('-'*23)

s6=Student(**my_dict)
print(s6)