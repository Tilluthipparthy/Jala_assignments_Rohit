# 1. Add integer values of an array
arr = [1, 2, 3, 4, 5]
s = 0
i = 0
while i < 5:
    s = s + arr[i]
    i = i + 1
print(s)

# 2. Average value of array of integers
arr2 = [10, 20, 30, 40, 50]
s2 = 0
i = 0
count = 0
while i < 5:
    s2 = s2 + arr2[i]
    count = count + 1
    i = i + 1
avg = s2 / count
print(avg)

# 3. Find index of an array element
arr3 = [4, 8, 12, 16, 20]
num = 12
i = 0
while i < 5:
    if arr3[i] == num:
        print(i)
    i = i + 1

# 4. Test if array contains a specific value
arr4 = [3, 6, 9, 12, 15]
value = 9
i = 0
found = False
while i < 5:
    if arr4[i] == value:
        found = True
    i = i + 1
print(found)

# 5. Remove a specific element from array
arr5 = [2, 4, 6, 8, 10]
remove_value = 6
new_arr = []
i = 0
while i < 5:
    if arr5[i] != remove_value:
        new_arr.append(arr5[i])
    i = i + 1
print(new_arr)

# 6. Copy one array to another
arr6 = [11, 22, 33, 44]
copy_arr = []
i = 0
while i < 4:
    copy_arr.append(arr6[i])
    i = i + 1
print(copy_arr)

# 7. Insert an element at a specific position
arr7 = [1, 2, 3, 5]
pos = 3
element = 4
new_arr2 = []
i = 0
while i < 4:
    if i == pos - 1:
        new_arr2.append(element)
    new_arr2.append(arr7[i])
    i = i + 1
print(new_arr2)

# 8. Minimum and maximum value of array
arr8 = [9, 5, 2, 7, 1]
min_v = arr8[0]
max_v = arr8[0]
i = 1
while i < 5:
    if arr8[i] < min_v:
        min_v = arr8[i]
    if arr8[i] > max_v:
        max_v = arr8[i]
    i = i + 1
print(min_v)
print(max_v)

# 9. Reverse an array
arr9 = [10, 20, 30, 40]
rev = []
i = 3
while i >= 0:
    rev.append(arr9[i])
    i = i - 1
print(rev)

# 10. Find duplicate values of an array
arr10 = [1, 2, 3, 2, 4, 1]
i = 0
while i < 6:
    j = i + 1
    while j < 6:
        if arr10[i] == arr10[j]:
            print(arr10[i])
        j = j + 1
    i = i + 1

# 11. Common values between two arrays
a1 = [1, 2, 3, 4]
a2 = [3, 4, 5, 6]
i = 0
while i < 4:
    j = 0
    while j < 4:
        if a1[i] == a2[j]:
            print(a1[i])
        j = j + 1
    i = i + 1

# 12. Remove duplicate elements
arr12 = [2, 3, 2, 4, 3, 5]
new_arr3 = []
i = 0
while i < 6:
    j = 0
    exists = False
    while j < len(new_arr3):
        if new_arr3[j] == arr12[i]:
            exists = True
        j = j + 1
    if not exists:
        new_arr3.append(arr12[i])
    i = i + 1
print(new_arr3)

# 13. Second largest number
arr13 = [10, 50, 20, 40, 30]
max1 = arr13[0]
i = 1
while i < 5:
    if arr13[i] > max1:
        max1 = arr13[i]
    i = i + 1
max2 = 0
i = 0
while i < 5:
    if arr13[i] != max1 and arr13[i] > max2:
        max2 = arr13[i]
    i = i + 1
print(max2)

# 14. Second smallest number
arr14 = [7, 2, 9, 4, 1]
min1 = arr14[0]
i = 1
while i < 5:
    if arr14[i] < min1:
        min1 = arr14[i]
    i = i + 1
min2 = 999999
i = 0
while i < 5:
    if arr14[i] != min1 and arr14[i] < min2:
        min2 = arr14[i]
    i = i + 1
print(min2)

# 15. Count even and odd numbers
arr15 = [1, 2, 3, 4, 5, 6]
even = 0
odd = 0
i = 0
while i < 6:
    if arr15[i] % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
    i = i + 1
print(even)
print(odd)

# 16. Difference between largest and smallest
arr16 = [8, 3, 15, 1]
minx = arr16[0]
maxx = arr16[0]
i = 1
while i < 4:
    if arr16[i] < minx:
        minx = arr16[i]
    if arr16[i] > maxx:
        maxx = arr16[i]
    i = i + 1
print(maxx - minx)

# 17. Verify array contains 12 and 23
arr17 = [10, 12, 15, 23, 30]
h12 = False
h23 = False
i = 0
while i < 5:
    if arr17[i] == 12:
        h12 = True
    if arr17[i] == 23:
        h23 = True
    i = i + 1
print(h12 and h23)

# 18. Remove duplicate elements and return new array
arr18 = [1, 2, 2, 3, 4, 4]
new_arr4 = []
i = 0
while i < 6:
    j = 0
    found = False
    while j < len(new_arr4):
        if new_arr4[j] == arr18[i]:
            found = True
        j = j + 1
    if not found:
        new_arr4.append(arr18[i])
    i = i + 1
print(new_arr4)
