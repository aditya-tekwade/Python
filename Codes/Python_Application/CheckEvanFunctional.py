val = int(input("Give No:- "))


CheckEven = lambda A : (A % 0 == 0)
Ans = CheckEven(val)

if Ans == True:
    print("No is Even")
else:
    print("No is Odd")


