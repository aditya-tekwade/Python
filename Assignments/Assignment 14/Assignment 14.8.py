def main():
    No1 = int(input("Give First Number:- "))
    No2 = int(input("Give Second Number:- "))

    Addition = lambda No1, No2: No1 + No2

    Result = Addition(No1, No2)

    print("Addition Is:- ", Result)

if __name__ == "__main__":
    main()


# Output
# Give First Number:- 32
# Give Second Number:- 65
# Addition Is:-  97
