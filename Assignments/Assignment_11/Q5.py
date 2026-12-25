num = int (input("Enter the no:"))
temp = num   #Stores a copy of the original number because the value of num will change inside the loop.
rev = 0      #Initializes the reverse number with 0.

while num > 0:
    digit = num % 10       #Extracts the last digit of the number.
    rev = rev * 10 + digit #Builds the reverse number by adding the extracted digit.
    num = num // 10        #Removes the last digit from the number.

if temp == rev:            #Checks whether the original number and reversed number are equal.
    print("Palindrome no")
else:
    print("Is is not palindrome no")    