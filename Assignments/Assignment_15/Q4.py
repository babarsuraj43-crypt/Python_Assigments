from functools import reduce    #Imports the reduce() function.

numbers = [1,2,3,4,5]

total = reduce(lambda a,b: a + b, numbers) #reduce() = Applies the lambda function repeatedly to calculate the sum of all elements.

print("Addition is: ",total)