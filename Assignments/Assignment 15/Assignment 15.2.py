def main():
    Data = [1,2,3,4,5,6]

    Result = list(filter(lambda No: No % 2 == 0, Data))

    print("Input Data:- ", Data)
    print("Even Numbers:- ", Result)

if __name__ == "__main__":
    main()