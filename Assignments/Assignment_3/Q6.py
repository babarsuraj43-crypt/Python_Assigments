import sys

Value = input("Enter value:")

print("Data Type",type(Value))
print("Memory Type",id(Value))
print("Size in bytes",sys.getsizeof(Value))