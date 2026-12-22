def main():
    No1 = int(input("Give First No 1:- "))
    No2 = int(input("Give First No 2:- "))

    ChkGreater(No1,No2)

def ChkGreater(No1,No2):
    if No2 > No1:
        print("No2 is greater")
    elif No2 < No1:
        print("No1 is greater")
    else:
        print("Both no are same")


if __name__ == "__main__":
    main()


# Output 
# Give First No 1:- 10
# Give First No 2:- 20
# No2 is greater