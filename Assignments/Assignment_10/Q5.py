def odd():
    num = int(input("Enter the no:"))

    for i in range(1,num +1):    #Loops from 1 to the given number.
        if i % 2 == 1:           #Checks whether the number is odd.
            print(i)             # prints only odd

odd()