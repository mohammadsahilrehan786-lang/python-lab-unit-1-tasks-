# Unit 5B - Task 2: Multiple and Multilevel Inheritance

# Multilevel inheritance
class A:
    def feature_a(self):
        print("Feature A")

class B(A):
    def feature_b(self):
        print("Feature B")

class C(B):
    def feature_c(self):
        print("Feature C")

obj = C()
obj.feature_a()
obj.feature_b()
obj.feature_c()

# Multiple inheritance
class Father:
    def skill_f(self):
        print("Father skill")

class Mother:
    def skill_m(self):
        print("Mother skill")

class Child(Father, Mother):
    pass

child = Child()
child.skill_f()
child.skill_m()
