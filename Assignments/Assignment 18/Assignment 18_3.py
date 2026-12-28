def main():
    No = int(input("Enter number of elements: "))
    Data = []

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Result = Minimum(Data)
    print("Minimum number is:", Result)

def Minimum(Data):
    Min = Data[0]

    for i in Data:
        if i < Min:
            Min = i

    return Min

if __name__ == "__main__":
    main()