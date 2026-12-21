import sys

x = input("enter a value:")

print("data type:", type(x))
print("memory address:", id(x))
print("size in bytes:", sys.getsizeof(x))