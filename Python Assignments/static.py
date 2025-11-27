# Static variable through class
class Test1:
    x = 10

print(Test1.x)

# Static variable through instance
class Test2:
    x = 20

a = Test2()
print(a.x)

# Change static variable in instance
a.x = 30
print(a.x)
b = Test2()
print(b.x)

# Change static variable in class
Test2.x = 40
print(a.x)
print(b.x)
