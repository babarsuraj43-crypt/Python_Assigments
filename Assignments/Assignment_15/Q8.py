number = [13,42,56,37,40,20,66,60,75,90]

result = list(filter(lambda x : x % 3== 0 & x % 5 == 0,number))

#lambda x: x % 3 == 0 and x % 5 == 0 = Checks whether a number is divisible by both 3 and 5.
#filter() = Selects only numbers that satisfy both conditions.
#list() = Converts the filter object into a list.

print("Numbers : ",result)