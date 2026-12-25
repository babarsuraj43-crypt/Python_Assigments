from functools import reduce

num = [12,56,35,87,65]

min = reduce(lambda a,b: a if a<b else b,num)

print("Min no: ",min)