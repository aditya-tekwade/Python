from MarvellousNum import *

def main():
    No = int(input("Enter number of elements: "))
    Data = []

    for i in range(No):
        Value = int(input("Enter element: "))
        Data.append(Value)

    Result = ListPrime(Data)
    print("Addition of prime numbers is:", Result)

def ListPrime(Data):
    Total = 0

    for i in Data:
        if ChkPrime(i):
            Total = Total + i

    return Total

if __name__ == "__main__":
    main()