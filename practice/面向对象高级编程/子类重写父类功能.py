
#1.老师父类。
class Master:
    def __init__(self):
        self.kongfu='[古法煎饼果子配方]'

    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')

# 2. 黑马学校类

class School:
    #2.1属性
    def __init__(self):
        self.kongfu='[黑马AI煎饼果子配方]'
    def make_cake(self):
        print(f'运用{self.kongfu}制作煎饼果子')
# 3.徒弟类
class Prentice(School,Master):
    # # def __init__(self):
    # #     self.kongfu='[黑马AI煎饼果子配方]'


    # # def make_cake(self):
    # #     print(f'运用{self.kongfu}制作煎饼果子')
    #   def make_master_cake(self):
    #        Master.__init__(self)
    #        Master.make_cake(self)
    #   def make_school_cake(self):
    #        School.__init__(self)
    #        School.make_cake(self)
    def __init__(self):
        self.kogfu='[独创煎饼果子技术]'
        self._money=200000
    def get_money(self):
        return self._money
    def set_money(self):
        self._money=500

    def make_cake(self):
        print(f'运用{self.kongfu}')
#4.测试
class Tusun(Prentice):
    pass
if __name__ == '__main__':
       xiaoqiu=Tusun()
       print(xiaoqiu._money)
       print(xiaoqiu.get_money())
       xiaoqiu.set_money()
       print(xiaoqiu.get_money())