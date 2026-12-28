def main():
    No1 = int(input("Give one number for Check Even / Odd :- "))
    ChkNum(No1)


def ChkNum(No1):
    if No1 % 2 == 0:
        print(f"{No1} This number is Even")
    else:
        print(f"{No1} This number is Odd")

if __name__ == "__main__":
    main()