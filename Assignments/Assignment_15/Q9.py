from  functools import reduce

num = [1,2,3,4,5]

prduct = reduce(lambda x,y: x* y,num)
# lambda x, y: x * y = Multiplies two numbers.
#reduce() = Repeatedly multiplies all elements and returns a single result.
#1 × 2 = 2
#2 × 3 = 6
#6 × 4 = 24
#24 × 5 = 120
print("Product:",prduct)