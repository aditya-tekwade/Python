from functools import reduce

def main():
    Data = [1,2,3,4,5]

    Result = reduce(lambda No1, No2: No1 * No2, Data)

    print("Input Data:- ", Data)
    print("Multiplication Is:- ", Result)

if __name__ == "__main__":
    main()