def main():
    No1 = int(input("Give one number :- "))
    ChkNum(No1)
    
def ChkNum(No1):
    if No1 == 0:
        print("Number is Zero")
    elif No1 < 0:
        print("Number is Negtive")
    elif No1 > 0:
        print("Number is Positive")
    else:
        print("Give Correct Value")

if __name__ == "__main__":
    main()