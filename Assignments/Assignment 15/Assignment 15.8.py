def main():
    Data = [10,15,20,30,45,50,60]

    Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Data))

    print("Input Data:- ", Data)
    print("Divisible By 3 And 5:- ", Result)

if __name__ == "__main__":
    main()