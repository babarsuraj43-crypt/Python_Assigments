num = int(input("Enter the no: "))     #Accepts a number from the user.

if num <= 1:                          #0, 1 and negative numbers are not prime.
    print(num,"It is not prime no")
else:
    for i in range(2,num):           #Checks divisibility from 2 to num-1.
        if num % i == 0:              #Checks whether the number is completely divisible. 
            print(num,"It is not prime")
            break                    #Stops the loop if a divisor is found.
    else:
        print(num,"It is prime")