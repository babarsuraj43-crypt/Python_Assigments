num = int(input("Enter the no:"))
count = 0                           #Initializes the digit counter.

while num > 0:                      #Repeats until the number becomes 0.
    num = num // 10                 #Removes the last digit.
    count = count + 1               #Increases the digit count by 1.

print("Total digits of no: ",count)