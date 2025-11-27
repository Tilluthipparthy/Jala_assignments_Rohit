# Class A
class A:
    def method1(self):
        print("A - method1")
    def method2(self):
        print("A - method2")
    def common(self):
        print("A - common")

# Class B inherits A
class B(A):
    def method1(self):
        print("B - method1")
    def method2(self):
        print("B - method2")
    def common(self):
        print("B - common")

# Class C inherits B
class C(B):
    def method1(self):
        print("C - method1")
    def method2(self):
        print("C - method2")
    def common(self):
        print("C - common")

a = A()
b = B()
c = C()

a.method1()
a.method2()
a.common()

b.method1()
b.method2()
b.common()
A.common(b)

c.method1()
c.method2()
c.common()
A.common(c)

print(a.__dict__)
print(b.__dict__)
print(c.__dict__)
