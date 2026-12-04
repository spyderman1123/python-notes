# class Animal:
#     def speak(self):
#         print('动物会叫')


# class Dog(Animal):
#     # def speak(self):
#     #     print('狗叫:汪汪汪')
#  pass

# class Cat(Animal):
#     def speak(self):
#         print('猫叫:喵喵喵')
# def make_noise(an:Animal):
#     an.speak()
# class Car:
#     def speak(self):
#         print('车叫:嘀嘀嘀')

# if __name__=='__main__':
#     d=Dog()
#     c=Cat()
#     make_noise(d)
#     make_noise(c)
#     print('-'*34)
#     c=Car()
#     make_noise(c)



class HeroFighter:
    def power(self):
        return 60

class AdvHeroFighter(HeroFighter):
    def power(self):
        return 80
class EnemyFighter:
    def power(self):
        return 70
def object_play(hero,enemy):
    if hero.power()>=enemy.power():
        print('英雄机 战胜 敌机')
    else:
        print('英雄机 惜败 敌机')


if __name__=='__main__':
 h1=HeroFighter()
 e1=EnemyFighter()
 if h1.power()>=e1.power():
     print('英雄机1代战胜敌机1代')
 else:
     print('敌机1代惜败英雄机1代')
     
 print('-'*34)
 h2=AdvHeroFighter()
 e1=EnemyFighter()
 if h2.power()>=e1.power():
     print('英雄机2代战胜敌机1代')
 else:
     print('英雄机2代惜败敌机1代')

 print('-'*34)

h1=HeroFighter()
h2=AdvHeroFighter()
e1=EnemyFighter()
object_play(h1,e1)
print('-'*34)
object_play(h2,e1)