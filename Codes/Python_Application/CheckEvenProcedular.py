def CheckEven(no):
    if no % 2 == 0:
         return True
    else:
         return False

Val = int(input("Give one number:-"))

Result = CheckEven(Val)

if Result  == True:
    print("Number is Even")
else:
    print("Number is Odd")
