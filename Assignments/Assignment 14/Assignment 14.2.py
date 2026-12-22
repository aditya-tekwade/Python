def main():
    No1 = int(input("Give One Number:- "))

    Cube = lambda No1: No1 * No1 * No1

    Result = Cube(No1)

    print("Cube Is:- ", Result)

if __name__ == "__main__":
    main()


# Output
# Give One Number:- 25
# Cube Is:-  15625