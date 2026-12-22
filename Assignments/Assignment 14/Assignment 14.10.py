def main():
    No1 = int(input("Give First Number:- "))
    No2 = int(input("Give Second Number:- "))
    No3 = int(input("Give Third Number:- "))

    Maximum = lambda No1, No2, No3: No1 if No1 >= No2 and No1 >= No3 else No2 if No2 >= No3 else No3

    Result = Maximum(No1, No2, No3)

    print("Maximum Number Is:- ", Result)

if __name__ == "__main__":
    main()


#Output
# Give First Number:- 10
# Give Second Number:- 20
# Give Third Number:- 30
# Maximum Number Is:-  30