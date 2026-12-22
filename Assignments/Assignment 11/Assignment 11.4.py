def main():
    No1 = list(input("Give One Number:- "))

    Result  = Demo(No1)

    print("Reverse Is :- ",Result)

def Demo(No1):
    Result = list()
    for i in range(len(No1),-1,-1):
        Result.append(i)
        
    return Result


if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 5000
# Total digit in Number 4