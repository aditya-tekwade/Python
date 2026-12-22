def main():
    No1 = list(input("Give One Number:- "))

    Result  = Demo(No1)

    print("Total digit in Number",Result)

def Demo(No1):
    Result = 0
    for i in No1:
        Result = Result + 1

    return Result


if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 5000
# Total digit in Number 4