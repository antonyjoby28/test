class Vehicle:
    def vehicle_info(self):
        print("inside vehicle class")
#child class
class Car(Vehicle):
    def car_info(self):
        print('inside car class')        

# create object of car

c1=Car()
# accsee vehicles info using car object
c1.vehicle_info()
c1.car_info()


class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def great(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."
    
    def __repr__(self):
        return f"Person(name={self.name!r}, age={self.age!r})"
    
p1 = Person("Alice",25)
p2 = Person("Bob",30)

print(p1)
print(p1.great())
print(p2.name,p2.age)
        