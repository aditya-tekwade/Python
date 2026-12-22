def main():
    No1 = int(input("Give First No 1:- "))

    NoCube = GetCube(No1)
    print("Cube of", No1 ,"is", NoCube)

def GetCube(No1):
    return No1 * No1 * No1


if __name__ == "__main__":
    main()


# Output 
# Give First No 1:- 5
# Cube of 5 is 125