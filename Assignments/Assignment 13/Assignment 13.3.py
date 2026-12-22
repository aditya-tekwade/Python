def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    if(Result == True):
        print(No1, "Is Perfect Number")
    else:
        print(No1, "Is Not Perfect Number")


def Demo(No1):
    Sum = 0

    for i in range(1, No1, 1):
        if(No1 % i == 0):
            Sum = Sum + i
        else:
            pass

    if(Sum == No1 and No1 > 1):
        return True
    else:
        return False


if __name__ == "__main__":
    main()


# Output
# Give One Number:- 6
# 6 Is Perfect Number