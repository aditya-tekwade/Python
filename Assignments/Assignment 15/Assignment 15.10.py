def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    Result = len(list(filter(lambda No: No % 2 == 0, Data)))

    print("Input Data:- ", Data)
    print("Count Of Even Numbers:- ", Result)

if __name__ == "__main__":
    main()