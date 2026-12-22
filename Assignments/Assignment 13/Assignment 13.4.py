def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    print("Binary Equivalent Of", No1, "Is", Result)


def Demo(No1):
    Result = ""

    if(No1 == 0):
        return "0"

    while(No1 > 0):
        Rem = No1 % 2
        Result = str(Rem) + Result
        No1 = No1 // 2

    return Result


if __name__ == "__main__":
    main()


# Output
# Give One Number:- 10
# Binary Equivalent Of 10 Is 1010