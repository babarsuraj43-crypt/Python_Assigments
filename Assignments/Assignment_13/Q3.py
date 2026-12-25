def Perfect():
    num = int(input("Enter the no:"))
    total = 0     #Initializes total to store the sum of factors.

    for i in range(1,num):   #Runs a loop from 1 to num - 1.
        if num % i == 0:     #Checks whether the number is completely divisible by i (remainder is 0).
            total = total + i  #If i is a factor, adds it to the total.

    if total == num:  #Checks whether the sum of factors is equal to the original number. If yes, it is a Perfect Number; otherwise, it is not.
        print(num,"It a Perfect no")
    else:
        print(num,"It not a Perfect no")

Perfect()     
