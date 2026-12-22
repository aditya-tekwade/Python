def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    print ("Even No till",No1 ,"Is" , Result)

def Demo(No1):
    Result = []
    for i in range(1 , No1 +1 , 1):
        if(i % 2 == 0):
            Result.append(i)
        else:
            pass
    return Result

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 10
# Even No till 10 Is [2, 4, 6, 8, 10]
