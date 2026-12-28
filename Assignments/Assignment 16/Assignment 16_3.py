def main():
    No1 = int(input("Give First number for Addtion :- "))
    No2 = int(input("Give Second number for Addtion :- "))

    print (Add(No1, No2))


def Add(No1, No2):
    return f"Addtion is:{No1 + No2}"
if __name__ == "__main__":
    main()