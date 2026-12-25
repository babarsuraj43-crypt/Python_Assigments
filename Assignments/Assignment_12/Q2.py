num = int (input("Enter the no: "))
print("Factor of",num,"are:" )

for i in range(1, num + 1):    #Runs the loop from 1 up to the given number.
    if num % i == 0:           #Checks whether the number is completely divisible by i (remainder is 0).
        print(i)               #Prints i if it is a factor of the given number.