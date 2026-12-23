def Factorial():
    num = int(input("Enter the no:"))
    fact = 1            #Initializes factorial with 1

    for i in range(1, num + 1):   #Runs the loop from 1 to N.
        fact = fact * i            #Multiplies each number with the previous result.

    print(fact)

Factorial()    #call function
        