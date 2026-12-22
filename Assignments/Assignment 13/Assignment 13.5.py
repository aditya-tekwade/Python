def main():
    No1 = int(input("Give Marks:- "))

    Result = Demo(No1)

    print("Grade Is", Result)


def Demo(No1):
    if(No1 < 0 or No1 > 100):
        Result = "Invalid Marks"
    elif(No1 >= 75):
        Result = "Distinction"
    elif(No1 >= 60):
        Result = "First Class"
    elif(No1 >= 50):
        Result = "Second Class"
    else:
        Result = "Fail"

    return Result


if __name__ == "__main__":
    main()


# Output
# Give Marks:- 80
# Grade Is Distinction