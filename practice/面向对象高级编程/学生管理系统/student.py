
"""
该文件用于记录 学生类,学生的属性信息:姓名,性别,年龄,手机号,描述信息.
"""
# 1.定义学生类
class Student:
    #2.定义魔法方法,初始化属性信息
    def __init__(self,name,gender,age,phone,desc):

        """
        :param name: 学生姓名
        :param gender:性别
        :param  age:年龄
        :param phone:手机号
        :param desc:描述信息
        """
        self.name=name
        self.gender=gender
        self.age=age
        self.phone=phone
        self.desc=desc


    def __str__(self):
        """
        该魔法方法用于打印学生信息
        :return
        """
        return f'学生姓名: {self.name}, 性别:{self.gender},年龄:{self.age},手机号:{self.phone},描述信息:{self.desc}'


    # 4.测试
if __name__== '__main__':
    s = Student(name='zhangsan', gender='男', age=18, phone='13112345', desc='学生')
    print(s)
