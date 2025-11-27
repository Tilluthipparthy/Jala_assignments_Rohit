# 1. Write a program to print your name
print("Rohit")

# 2. Single line and multi-line comment example
a = "single line comment"
b = "multi line comment"
print(a)
print(b)

# 3. Variables of different data types
a = 10
b = True
c = 'A'
d = 3.14
e = 5.12345
print(a)
print(b)
print(c)
print(d)
print(e)

# 4. Local and Global variables with same name
x = "global"
def test():
    x = "local"
    print(x)
    g = globals()
    print(g["x"])
test()
