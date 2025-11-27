# Package A
class AClass:
    def __init__(self):
        self.name = "AClass instance"
    def hello(self):
        print("Hello from AClass")

# Package B
class BClass:
    def __init__(self):
        self.name = "BClass instance"
    def greet(self):
        print("Greet from BClass")

# Using both classes
a = AClass()
b = BClass()

a.hello()
b.greet()
