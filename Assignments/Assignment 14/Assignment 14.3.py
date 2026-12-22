def main():
    No1 = int(input("Give First Number:- "))
    No2 = int(input("Give Second Number:- "))

    Maximum = lambda No1, No2: No1 if No1 > No2 else No2

    Result = Maximum(No1, No2)

    print("Maximum Number Is:- ", Result)

if __name__ == "__main__":
    main()



# Output
# Give First Number:- 12
# Give Second Number:- 20
# Maximum Number Is:-  20
