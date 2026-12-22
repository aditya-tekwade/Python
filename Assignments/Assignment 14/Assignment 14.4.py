def main():
    No1 = int(input("Give First Number:- "))
    No2 = int(input("Give Second Number:- "))

    Minimum = lambda No1, No2: No1 if No1 < No2 else No2

    Result = Minimum(No1, No2)

    print("Minimum Number Is:- ", Result)

if __name__ == "__main__":
    main()


# Output
# Give First Number:- 10
# Give Second Number:- 52 
# Minimum Number Is:-  10