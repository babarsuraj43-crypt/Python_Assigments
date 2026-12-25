def Binary():
    num = int(input("Enter the no:"))

    binary = bin(num)   #Converts the decimal number into its binary equivalent.

    print("Binary equivalent is:",binary[2:]) #Removes the first two characters (0b) from the binary string.
Binary()