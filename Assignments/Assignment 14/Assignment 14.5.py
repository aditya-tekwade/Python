def main():
    No1 = int(input("Give One Number:- "))

    CheckEven = lambda No1: No1 % 2 == 0

    Result = CheckEven(No1)

    print("Is Number Even:- ", Result)

if __name__ == "__main__":
    main()


# Output
# Give One Number:- 10
# Is Number Even:-  True