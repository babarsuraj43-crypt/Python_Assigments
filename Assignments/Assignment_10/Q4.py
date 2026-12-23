def Even():
    num = int(input("Enter the no:"))

    for i in range(1,num +1):    #Loops from 1 to the given number.
        if i % 2 == 0:           #Checks whether the number is even.
            print(i)             # prints only even

Even()