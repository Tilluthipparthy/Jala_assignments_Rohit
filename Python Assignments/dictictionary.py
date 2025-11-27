# Create dictionary with 5 key-value pairs
students = {101:"Rohit",102:"Amit",103:"Sita",104:"Rekha",105:"Vikram"}
print(students)

# Adding values
students[106] = "Anita"
print(students)

# Updating values
students[101] = "Rohit Kumar"
print(students)

# Accessing value
print(students[102])

# Nested dictionary
nested = {1:{"name":"Rohit","age":20},2:{"name":"Amit","age":22}}
print(nested)

# Access nested values
print(nested[1]["name"])
print(nested[2]["age"])

# Print all keys
for k in students:
    print(k)

# Delete a value
del students[105]
print(students)
