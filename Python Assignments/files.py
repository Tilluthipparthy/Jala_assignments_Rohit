# Create and write to file first
f = open("sample.txt","w")
f.write("Hello World\nThis is a sample file\n")
f.close()

# Read text file
f = open("sample.txt","r")
data = f.read()
print(data)
f.close()

# Read file stream
f = open("sample.txt","r")
data = f.read()
print(data)
f.close()

# Read file with random access
f = open("sample.txt","r+")
f.seek(6)
f.write("Python")
f.close()

# Read file just to a particular index using seek
f = open("sample.txt","r")
f.seek(0)
data = f.read(12)
print(data)
f.close()

# Check read/write permissions
import os
path = "sample.txt"
print(os.access(path, os.R_OK))
print(os.access(path, os.W_OK))
