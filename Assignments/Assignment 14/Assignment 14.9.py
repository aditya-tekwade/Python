def main():
    No1 = int(input("Give First Number:- "))
    No2 = int(input("Give Second Number:- "))

    Multiplication = lambda No1, No2: No1 * No2

    Result = Multiplication(No1, No2)

    print("Multiplication Is:- ", Result)

if __name__ == "__main__":
    main()



# Output
# Give First Number:- 10
# Give Second Number:- 96
# Multiplication Is:-  960