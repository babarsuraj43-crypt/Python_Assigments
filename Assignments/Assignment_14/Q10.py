larg = lambda a,b,c: a if a>b and a>c else (b if b>c else c)

No1 = int(input("enter 1st no:"))
No2 = int(input("enter 2nd no:"))
No3 = int(input("enter 3rd no:"))

print("large no is: ",larg(No1,No2,No3))