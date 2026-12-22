def main():
    No1 = int(input("Give One Number:- "))

    Result = Demo(No1)

    print ("sum of First N No is", Result)

def Demo(No1):
    Sum = 0
    for i in range(1 , No1 +1 , 1):
        Sum = i + Sum
    return Sum

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 5
# sum of of First N No is 15
