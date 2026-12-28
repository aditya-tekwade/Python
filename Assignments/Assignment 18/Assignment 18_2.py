def main():
    No = int(input("Enter number of elements: "))
    Data = []

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Result = Maximum(Data)
    print("Maximum number is:", Result)

def Maximum(Data):
    Max = Data[0]

    for i in Data:
        if i > Max:
            Max = i

    return Max

if __name__ == "__main__":
    main()