def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    print ("Odd No till",No1 ,"Is" , Result)

def Demo(No1):
    Result = []
    for i in range(1 , No1 +1 , 1):
        if(i % 2 != 0):
            Result.append(i)
        else:
            pass
    return Result

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 10
# Odd No till 10 Is [1, 3, 5, 7, 9]
