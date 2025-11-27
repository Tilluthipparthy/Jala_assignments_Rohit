# 1. Print Bright IT Career 10 times
for i in range(10):
    print("Bright IT Career")

# 2. Print 1 to 20 using while
x = 1
while x <= 20:
    print(x)
    x = x + 1

# 3. Equal and not equal
a = 10
b = 20
print(a == b)
print(a != b)

# 4. Print odd and even numbers
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "even")
    else:
        print(i, "odd")

# 5. Largest among three
a = 10
b = 50
c = 20
if a > b and a > c:
    print(a)
elif b > c:
    print(b)
else:
    print(c)

# 6. Even numbers between 10 and 20 using while
x = 10
while x <= 20:
    if x % 2 == 0:
        print(x)
    x = x + 1

# 7. 1 to 10 using do-while style
x = 1
while True:
    print(x)
    x = x + 1
    if x > 10:
        break

# 8. Armstrong number
n = 153
s = 0
temp = n
while temp > 0:
    d = temp % 10
    s = s + d*d*d
    temp = temp // 10
if s == n:
    print("armstrong")
else:
    print("not armstrong")

# 9. Prime or not
n = 7
c = 0
for i in range(1, n+1):
    if n % i == 0:
        c = c + 1
if c == 2:
    print("prime")
else:
    print("not prime")

# 10. Palindrome
n = 121
temp = n
rev = 0
while temp > 0:
    d = temp % 10
    rev = rev*10 + d
    temp = temp // 10
if rev == n:
    print("palindrome")
else:
    print("not palindrome")

# 11. EVEN/ODD using switch (simulated)
n = 4
if n % 2 == 0:
    print("even")
else:
    print("odd")

# 12. Gender M/F
g = 'F'
if g == 'M':
    print("Male")
else:
    print("Female")
