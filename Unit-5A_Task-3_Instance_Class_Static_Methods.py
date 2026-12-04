# Unit 5A - Task 3: Instance, Class and Static Methods

class Demo:
    college = "RVRJC"

    def show_student(self, name):
        print("Instance:", name)

    @classmethod
    def show_college(cls):
        print("Class:", cls.college)

    @staticmethod
    def info():
        print("Static: Utility method")

obj = Demo()
obj.show_student("Anu")
Demo.show_college()
Demo.info()
