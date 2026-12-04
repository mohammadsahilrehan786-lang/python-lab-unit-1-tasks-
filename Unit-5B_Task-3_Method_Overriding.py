# Unit 5B - Task 3: Method Overriding

class Animal:
    def sound(self):
        print("Some sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

a = Animal()
d = Dog()

a.sound()
d.sound()
