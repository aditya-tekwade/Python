def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    print ("Factorial of",No1,"is", Result)

def Demo(No1):
    Result = 1
    for i in range(1 , No1 + 1 , 1):
        Result = i * Result
    return Result

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 5
# Factorial of 5 is 120
