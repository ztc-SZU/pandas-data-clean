class Animal:
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("汪汪汪")
class Cat(Animal):
    def speak(self):
            print("喵喵喵")
def make(animal:Animal):
     animal.speak()
# 演示多态
dog=Dog()
cat=Cat()
make(dog)
make(cat)