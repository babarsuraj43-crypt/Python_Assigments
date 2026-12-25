num = int (input("Enter the no: "))
total = 0 

while num > 0:
    digit = num % 10          #Extracts the last digit.
    total = total + digit     #Adds each digit to the total
    num = num // 10           #Removes the last digit.

print("Sum of all the digit:",total)
