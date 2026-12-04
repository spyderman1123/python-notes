# class Student(object):
#     def get_score(self):
#          return self._score

#     def set_score(self, value):
#         if not isinstance(value, int):
#             raise ValueError('score must be an integer!')
#         if value < 0 or value > 100:
#             raise ValueError('score must between 0 ~ 100!')
#         self._score = value



class Student(object):
    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        if not isinstance(value, int):
            raise ValueError('score must be an integer!')
        if value < 0 or value > 100:
            raise ValueError('score must between 0 ~ 100!')
        self._score = value
#  s = Student()
#  s.score = 60 # OK，实际转化为s.score(60)
#  s.score # OK，实际转化为s.score()
# 60
# >>> s.score = 9999
# Traceback (most recent call last):
#   ...
# ValueError: score must between 0 ~ 100!
# s=Student()
# s.score=60
# print(s.score)
# s.score=9999


class Screen(object):
    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._height = value

    @property
    def resolution(self):
        return self.width * self.height  # 计算分辨率，只读属性


# 测试:
s = Screen()
s.width = 1024   # 触发 @width.setter，给 _width 赋值
s.height = 768   # 触发 @height.setter，给 _height 赋值
print('resolution =', s.resolution)

if s.resolution == 786432:
    print('测试通过!')
else:
    print('测试失败!')
