# Default, one-arg, two-arg constructors
class Demo:
    def __init__(self, a=None, b=None):
        if a == None and b == None:
            self.info = "default constructor"
        elif b == None:
            self.info = "one-arg constructor " + str(a)
        else:
            self.info = "two-arg constructor " + str(a) + " " + str(b)

d1 = Demo()
d2 = Demo(5)
d3 = Demo(5, 10)

print(d1.info)
print(d2.info)
print(d3.info)

# Constructor in super and child class
class Super:
    def __init__(self, x=0):
        self.x = x

class Child(Super):
    def __init__(self,x=0,y=0):
        Super.__init__(self, x)
        self.y = y

c = Child(2,3)
print(c.x)
print(c.y)
