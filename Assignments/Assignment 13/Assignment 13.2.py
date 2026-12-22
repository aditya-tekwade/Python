def main():
    No1 = float(input("Give Radius:- "))

    Result = Demo(No1)

    print("Area of Circle Is", Result)


def Demo(No1):
    Result = 3.14 * No1 * No1
    return Result


if __name__ == "__main__":
    main()


# Output
# Give Radius:- 5
# Area of Circle Is 78.5