num = int(input("Enter the no:"))
rev = 0

while num> 0:
    digit = num % 10         #Extracts the last digit.
    rev = rev * 10 + digit   #Adds the extracted digit to the reverse number.
    num = num // 10          #Removes the last digit.

print("Reverse no is: ",rev)