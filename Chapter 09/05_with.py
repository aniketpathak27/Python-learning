f = open("file.txt")
print(f.read())
f.close()

# The same can be written using width statements like this:
with open("file.txt") as f:
    print(f.read())

# you don't have to use f.close explicitily to close the file
