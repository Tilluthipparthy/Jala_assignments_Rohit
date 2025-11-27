# Different ways creating a string
s1 = "hello"
s2 = 'world'
s3 = ''.join(['a','b'])
print(s1)
print(s2)
print(s3)

# Concatenating two strings using +
a = "hello"
b = "world"
c = a + b
print(c)

# Finding the length of the string
s = "python"
count = 0
for ch in s:
    count = count + 1
print(count)

# Extract a string using Substring
s = "python"
sub = ""
i = 0
while i < 4:
    sub = sub + s[i]
    i = i + 1
print(sub)

# Searching in strings using index()
s = "python"
search = "t"
i = 0
pos = -1
while i < 6:
    if s[i] == search:
        pos = i
        break
    i = i + 1
print(pos)

# Comparing strings
s1 = "abc"
s2 = "abd"
if s1 == s2:
    print("0")
elif s1 < s2:
    print("-1")
else:
    print("1")

# startsWith() and endsWith()
s = "python"
print(s[0] == "p")
print(s[5] == "n")

# Trimming strings with strip()
s = "  hello  "
start = 0
end = 0
while start < 7 and s[start] == " ":
    start = start + 1
while end < 7 and s[6-end] == " ":
    end = end + 1
res = ""
i = start
while i <= 6 - end:
    res = res + s[i]
    i = i + 1
print(res)

# Replacing characters in strings
s = "banana"
new_s = ""
i = 0
while i < 6:
    if s[i] == "a":
        new_s = new_s + "o"
    else:
        new_s = new_s + s[i]
    i = i + 1
print(new_s)

# Splitting strings
s = "a,b,c"
arr = []
temp = ""
i = 0
while i < 5:
    if s[i] != ",":
        temp = temp + s[i]
    else:
        arr = arr + [temp]
        temp = ""
    i = i + 1
arr = arr + [temp]
print(arr)

# Converting integer to string
n = 123
s = ""
num = n
digits = []
while num > 0:
    digits = [chr(48 + num % 10)] + digits
    num = num // 10
s = ""
i = 0
while i < len(digits):
    s = s + digits[i]
    i = i + 1
print(s)

# Uppercase and lowercase
s = "Python"
up = ""
low = ""
i = 0
while i < 6:
    ch = s[i]
    if ch >= "a" and ch <= "z":
        up = up + chr(ord(ch) - 32)
    else:
        up = up + ch
    if ch >= "A" and ch <= "Z":
        low = low + chr(ord(ch) + 32)
    else:
        low = low + ch
    i = i + 1
print(up)
print(low)
