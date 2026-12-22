def main():
    No1 = int(input("Give One Number:- "))

    Square = lambda No1: No1 * No1

    Result = Square(No1)

    print("Square Is:- ", Result)

if __name__ == "__main__":
    main()


# output
# Give One Number:- 12
# Square Is:-  144