def main():
    No1 = list(input("Give One Number:- "))

    Result = Demo(No1)

    if Result == True:
        print("Palindrome")
    else:
        print("Not Palindrome")


def Demo(No1):
    Result = list()

    for i in range(len(No1) - 1, -1, -1):
        Result.append(No1[i])

    if No1 == Result:
        return True
    else:
        return False


if __name__ == "__main__":
    main()