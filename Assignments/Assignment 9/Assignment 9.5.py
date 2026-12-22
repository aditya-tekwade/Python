def main():
    No1 = int(input("Give First No 1:- "))

    IsDivisiable(No1)

def IsDivisiable(No1):
 if (No1 % 3 == 0) and (No1 % 5 == 0):
        print("No2 is Is Divisiable by 3 & 5")
 else:
        print("No2 is Is  not Divisiable by 3 & 5")

if __name__ == "__main__":
    main()


# Output 
# Give First No 1:- 15
# No2 is Is Divisiable by 3 & 5
