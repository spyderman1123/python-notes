"""
该文件用于完成学生管理系统的 具体业务的操作,即:增删改查,保存学生信息等...
"""

from student import Student
import time

class StudentCMS(object):
    #创建一个空列表,用于存储学生信息
    def __init__(self):
        self.stu_list=[]
        # self.stu_list=[
            
        #     Student(name='德华', gender='男', age=81, phone='111', desc='刻骨铭心'),
        #     Student(name='兰陵王', gender='男', age=22, phone='222', desc='会隐身'),
        #     Student(name='吕布', gender='男', age=40, phone='333', desc='老是空大'),
        #     Student(name='凯', gender='男', age=30, phone='444', desc='峡谷单挑王'),
        #     Student(name='李信', gender='男', age=33, phone='555', desc='偷塔老厉害了'),
                    
        # ]
    @staticmethod
    def show_view():
        print('*'*23)
        print('学生管理系统V2.0版')
        print('\t1添加学生信息')
        print('\t2删除学生信息')
        print('\t3修改学生信息')
        print('\t4查询单个学生信息')
        print('\t5查询所有学生信息')
        print('\t6退出系统')
        print('*'*23)

#4.定义函数,实现添加学生信息功能
    def add_student(self):
        #4.1提示用户输入学生信息,并接受.
        name=input('请输入学生姓名:')
        gender=input('请输入学生性别:')
        age=int(input('请输入学生年龄:'))
        phone=input('请输入学生电话:')
        desc=input('请输入学生描述信息:')
        #4.2把上述的信息封装成学生对象.
        stu=Student(name,gender,age,phone,desc)
        self.stu_list.append(stu)
        print(f'添加{name}学生信息成功!\n')

#5.定义函数，实现删除学生信息功能
    def del_student(self):
        del_name=input('请输入要删除的学生姓名:')
        for stu in self.stu_list:
            if stu.name==del_name:
                self.stu_list.remove(stu)
                print(f'学员{del_name} 信息删除成功!\n')
                break
        else:
                print('查无此人，请检查后重新删除!\n')

#6.定义函数,实现修改学生信息功能
    def update_student(self):
        upd_name=input('请输入要修改的学生姓名:')
        for stu in self.stu_list:
            if stu.name==upd_name:
                stu.gender=input('请录入修改后的性别: ')
                stu.age=int(input('请输入修改后的年龄: '))
                stu.phone=input('请输入修改后的电话: ')
                stu.desc=input('请输入修改后的描述信息: ')

                print(f'学员{upd_name} 信息修改成功!\n')
                break
        else:

             
                 print('查无此人,请检查后重新操作!\n')
#7.定义函数,实现查询单个学生信息功能
    def search_one_student(self):
        search_name=input('请输入要查找的学生姓名: ')
        for stu in self.stu_list:
            if stu.name==search_name:
                print(stu,end='\n\n')
                break
        else:
         print('查无此人,请检查后重新操作!\n')
#8.定义函数,实现查询所有学生信息功能

    def search_all_student(self):
        if len(self.stu_list)==0:
            print('暂无学生信息,请添加后查询！\n')
        else:
            for stu in self.stu_list:
                print(stu)
            print()


#9.定义函数,实现保存学生信息功能
    def save_student(self):
        with open('./stu_data.txt','w',encoding='utf-8') as desc_f:
            stu_dict=[stu.__dict__ for stu in self.stu_list]
            desc_f.write(str(stu_dict))


#10.定义函数Z，实现加载学生信息
    def load_student(self):
     try:
        with open('./stu_data.txt','r',encoding='utf-8') as src_f:
            stu_data=src_f.read()
            stu_list=eval(stu_data)
            if len(stu_list)==0:
                stu_list=[]
            self.stu_list=[Student(**stu_dict) for stu_dict in stu_list]
     except:
            with open('./stu_data.txt','w',encoding='utf-8') as src_f:
                pass


#11定义函数，把上述所有逻辑业务跑通

    def start(self):

        self.load_student()
        while True:
            time.sleep(1)
            StudentCMS.show_view()
            self.show_view()
            input_num = input('请输入您要操作的编号:')
            if input_num == '1':
                print('添加学生信息\n')
                self.add_student()
            elif input_num=='2':
                # print('删除学生信息\n')
                self.del_student()
            elif input_num=='3':
                # print('修改学生信息\n')
                self.update_student()
            elif input_num=='4':
                print('查询单个学生信息\n')
                self.search_one_student()
            elif input_num=='5':
                # print('查询所有学生信息\n')
                self.search_all_student()
            elif input_num=='6':
                self.save_student()
                print('保存学生信息\n')
            elif input_num=='0':
                result=input('您还确定退出吗？(Y/N)')
                if result.lower()=='y':
                   self.save_student()
                   print('谢谢您的使用，期待下次再会!')
                   break
            else:
                print('录入有误,请重新录入！\n')

#在main函数中测试
if __name__ == "__main__":
    cms=StudentCMS()
    cms.start()