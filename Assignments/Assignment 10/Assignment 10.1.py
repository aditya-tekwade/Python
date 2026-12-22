def main():
    No1 = int(input("Give One Number:- "))

    Demo(No1)

def Demo(No1):

    for i in range(1,11,1):
        print(No1*i , end=" ")

if __name__ == "__main__":
    main()


# Output 
# Give One Number:- 5
# 5 10 15 20 25 30 35 40 45 50 