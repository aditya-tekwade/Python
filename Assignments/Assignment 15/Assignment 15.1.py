def main():
    Data = [1,2,3,4,5,6]

    Result = list(map(lambda No: No * No, Data))

    print("Input Data:- ", Data)
    print("Square List:- ", Result)

if __name__ == "__main__":
    main()