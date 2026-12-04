# >>> type(123)
# <class 'int'>
# >>> type('str')
# <class 'str'>
# >>> type(None)
# <type(None) 'NoneType'>
print(type(123))
print(type('str'))
print(type(None))
# >>> type(abs)
# <class 'builtin_function_or_method'>
# >>> type(a)
# <class '__main__.Animal'>
print(type(abs))
# print(type(a))
# >>> type(123)==type(456)
# True
# >>> type(123)==int
# True
# >>> type('abc')==type('123')
# True
# >>> type('abc')==str
# True
# >>> type('abc')==type(123)
# False
print(type(123)==type(456))
print(type(123)==int)
print(type('abc')==type('123'))
print(type('abc')==str)
print(type('abc')==type(123))
# >>> import types
# >>> def fn():
# ...     pass
# ...
# >>> type(fn)==types.FunctionType
# True
# >>> type(abs)==types.BuiltinFunctionType
# True
# >>> type(lambda x: x)==types.LambdaType
# True
# >>> type((x for x in range(10)))==types.GeneratorType
# True
import types
def fn():
    pass
print(type(fn)==types.FunctionType)
print(type(abs)==types.BuiltinFunctionType)
print(type(lambda x: x) == types.LambdaType)
print(type((x for x in range(10)))==types.GeneratorType)
print(dir('ABC'))
# >>> class MyDog(object):
# ...     def __len__(self):
# ...         return 100
# ...
# >>> dog = MyDog()
# >>> len(dog)
# 100
class MyDog(object):
    def __len__(self):
        return 100

dog=MyDog()
print(len(dog))
print('ABC'.lower())
# >>> class MyObject(object):
# ...     def __init__(self):
# ...         self.x = 9
# ...     def power(self):
# ...         return self.x * self.x
# ...
# >>> obj = MyObject()

class MyObject(object):
     def __init__(self):
      self.x=9
     def power(self):
         return self.x*self.x
Obj=MyObject()
print(hasattr(Obj, 'x'))
print(Obj.x)
print(hasattr(Obj,'y'))
setattr(Obj,'y',19)
print(hasattr(Obj,'y'))
print(getattr(Obj,'y'))
print(Obj.y)
# print(getattr(Obj,'z'))
print(getattr(Obj, 'z', 404))
print(hasattr(Obj,'power'))
print(getattr(Obj,'power'))
fn = getattr(Obj, 'power')
print(fn)
print(fn())
def readImage(fp):
    if hasattr(fp, 'read'):
        return fp.read()
    return None
