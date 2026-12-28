def main():
    No = int(input("Enter number of elements: "))
    Data = []

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Search = int(input("Enter number to search: "))

    Result = Frequency(Data, Search)
    print("Frequency is:", Result)

def Frequency(Data, Search):
    Count = 0

    for i in Data:
        if i == Search:
            Count = Count + 1

    return Count

if __name__ == "__main__":
    main()