from functools import *

numbers = [13,25,63,95,78]

max = reduce(lambda a,b: a if a>b else b,numbers) #Compares two numbers and returns the greater number.

print("Max no: = ",max)