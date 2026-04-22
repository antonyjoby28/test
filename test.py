class Area:
    def Area_info(self):
        print("inside Area class")
# area of circle

class Circle(Area):
    def Circle_info(self):
        print("area of Circle is 3.14r*r")

class Square(Area):
    def Square_info(self):
        print("area of Square is a**2")
class Rectangle(Area):
    def Rectangle_info(self):
        print("area of Rectangle is L*B")        
c1=Circle()

c1.Circle_info()

s1=Square()

s1.Square_info()
 
r1=Rectangle()

r1.Rectangle_info()
