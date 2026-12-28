def main():
    No1 = int(input("Give one number :- "))
    ChkNum(No1)
    
def ChkNum(No1):
    if No1 % 5 == 0:
        print(f"{No1} Is Divisible by 5")
    else:
        print(f"{No1} Is Not Divisible by 5")

if __name__ == "__main__":
    main()