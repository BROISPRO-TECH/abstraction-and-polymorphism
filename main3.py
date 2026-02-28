class square:

    def __init__(self,side):
        self.side=side
    def area(self):
        print("Square's area  is ",self.side**2)

class Circle:

    def __init__(self,radius):
        self.radius=radius

        def area(self):
            print("My area is ",3.14*self.radius*self.radius)

ossquare=square(19)
ocircle=Circle(63)

for shape in (ossquare,ocircle):
    shape.area()