def main():
    No1 = int(input("Give One Number:- "))

    CheckOdd = lambda No1: No1 % 2 != 0

    Result = CheckOdd(No1)

    print("Is Number Odd:- ", Result)

if __name__ == "__main__":
    main()



# Output
# Give One Number:- 10
# Is Number Odd:-  False