def main():
    No1 = int(input("Give One Number:- "))

    Result  = Demo(No1)

    if Result == True:
        print(No1, "is Prime Number")
    else:
        print(No1, "is Not Prime Number")

def Demo(No1):
    if No1 <= 1:
        return False

    for i in range(2, No1):
        if No1 % i == 0:
            return False

    return True

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 17
# 17 is Prime Number