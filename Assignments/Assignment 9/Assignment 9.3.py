def main():
    No1 = int(input("Give First No 1:- "))

    Nosqure = GetSqure(No1)
    print("Squre of", No1 ,"is", Nosqure)
def GetSqure(No1):
    return No1 * No1


if __name__ == "__main__":
    main()


# Output 
# Give First No 1:- 5
# Squre of 5 is 25