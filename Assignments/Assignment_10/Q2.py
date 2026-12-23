def Demo():
    num = int(input("Enter the No:"))
    total = 0                          # Initializes the sum.

    for i in range(1, num + 1):        #Runs the loop from 1 to N.
        total = total + i              #Adds each number to the total. 
    print("Sum of the first",num,"natural no is",total)

Demo()    