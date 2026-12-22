def main():
    No1 = int(input("Give Length:- "))
    No2 = int(input("Give Width:- "))

    Result = Demo(No1, No2)

    print("Area of Rectangle Is", Result)


def Demo(No1, No2):
    Result = No1 * No2
    return Result


if __name__ == "__main__":
    main()


# Output
# Give Length:- 10
# Give Width:- 5
# Area of Rectangle Is 50