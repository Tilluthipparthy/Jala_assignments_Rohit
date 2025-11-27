# Generate Arithmetic Exception
a = 5
b = 0
print(a/b) 

# Handle Arithmetic Exception
try:
    print(a/b)
except:
    print("Arithmetic Exception")

# Method which throws exception
def div(x,y):
    print(x/y)

try:
    div(10,0)
except:
    print("Handled in main")

# Multiple catch blocks
try:
    x = int("abc")
    y = 10/0
except ZeroDivisionError:
    print("ZeroDivisionError")
except ValueError:
    print("ValueError")

# Throw exception with own message
try:
    raise Exception("This is my exception")
except Exception as e:
    print(e)

# Create your own exception
class MyError(Exception):
    pass

try:
    raise MyError("My custom error")
except MyError as e:
    print(e)

# Finally block
try:
    print(10/2)
finally:
    print("Finally executed")

# Generate other exceptions
# FileNotFoundException equivalent
try:
    f = open("nofile.txt","r")
except:
    print("File not found")

# ClassNotFoundException not applicable in Python

# IOException equivalent
try:
    f = open("/root/test.txt","r")
except:
    print("IO Exception")

# NoSuchFieldException equivalent
class MyClass:
    x = 5
obj = MyClass()
try:
    print(obj.y)
except:
    print("No such field")
