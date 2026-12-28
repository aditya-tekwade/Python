def main():
    No = int(input("Enter number of elements: "))
    Data = []

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Result = Addition(Data)
    print("Addition is:", Result)

def Addition(Data):
    Total = 0

    for i in Data:
        Total = Total + i

    return Total

if __name__ == "__main__":
    main()