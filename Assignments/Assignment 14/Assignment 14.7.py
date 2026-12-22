def main():
    No1 = int(input("Give One Number:- "))

    CheckDivisible = lambda No1: No1 % 5 == 0

    Result = CheckDivisible(No1)

    print("Is Number Divisible By 5:- ", Result)

if __name__ == "__main__":
    main()


# Output
# Give One Number:- 65
# Is Number Divisible By 5:-  True