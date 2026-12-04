# Unit 5B - Task 4: Polymorphism using Method Overriding

class Shape:
    def area(self):
        print("Undefined")

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Square:", self.side * self.side)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Circle:", 3.14 * self.radius * self.radius)

shapes = [Square(4), Circle(3)]

for shape in shapes:
    shape.area()
