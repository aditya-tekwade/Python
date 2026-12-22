def main():
    No1 = int(input("Give One Number:- "))
    Result = Demo(No1)

    print(Result)


def Demo(No1):
    Result = list()
    i = 1

    while i <= No1:
        if No1 % i == 0:
            Result.append(i)

        i = i + 1

    return Result


if __name__ == "__main__":
    main()


#Output
# Give One Number:- 12 
# [1, 2, 3, 4, 6, 12]