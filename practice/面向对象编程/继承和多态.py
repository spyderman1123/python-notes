class Animal(object):
    def run(self):
        print('Animal is running...')
class Dog(Animal):
    def run(self):
        print('Dog is runing...')
    def eat(self):
        print('Eating meat...')

class Husky(Dog):
    pass

class Cat(Animal):
    def run(self):
        print('Cat is runing...')
dog=Dog()
dog.run()
cat=Cat()
cat.run()
a=list()
b=Animal()
c=Dog()
h = Husky()
print(isinstance(a,list))
print(isinstance(b,Animal))
print(isinstance(c,Dog))
print(isinstance(c,Animal))
print(isinstance(b,Dog))
print(isinstance(h, Husky))

def run_twice(animal):
    animal.run()
    animal.run()
run_twice(Animal())
run_twice(Dog())
run_twice(Cat())

# class Tortoise(Animal):
#     def run(self):
#         print('Tortoise is running slowly...')
class Tortoise(Animal):
    def run (self):
        print('Tortoise is runing slowly...')

run_twice(Tortoise())
print(type(a))
