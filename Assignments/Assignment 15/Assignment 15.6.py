from functools import reduce

def main():
    Data = [10,20,5,40,30]

    Result = reduce(lambda No1, No2: No1 if No1 < No2 else No2, Data)

    print("Input Data:- ", Data)
    print("Minimum Number:- ", Result)

if __name__ == "__main__":
    main()